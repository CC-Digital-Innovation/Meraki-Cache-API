import os
import signal
import threading

import dotenv
import meraki
from loguru import logger

from cache_interface import cache_data


# Load environment variables.
dotenv.load_dotenv()
MERAKI_API_KEY = os.getenv("MERAKI_API_KEY")
MERAKI_ORG_IDS = os.getenv("MERAKI_ORG_IDS").split(",")  # Secret should be a CSV string of Meraki organization IDs.

# Connect to the Meraki Dashboard API.
MERAKI_DASHBOARD = meraki.DashboardAPI(api_key=MERAKI_API_KEY, output_log=False)


def get_org_appliance_uplink_status(org_id: str):
    try:
        response = MERAKI_DASHBOARD.appliance.getOrganizationApplianceUplinkStatuses(
            organizationId=org_id,
            total_pages='all'
        )
        cache_data(f"org_appliance_uplink_status_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e


def get_org_wireless_ssids_statuses_by_device(org_id: str):
    try:
        response = MERAKI_DASHBOARD.wireless.getOrganizationWirelessSsidsStatusesByDevice(
            organizationId=org_id,
            total_pages='all'
        )
        cache_data(f"org_wireless_ssids_statuses_by_device_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e

    
# This function will give us the availability of ALL devices in the org. This
# is a good function to seed the cache if needed on startup or in case of a
# cache miss. This should be called first and then subsequent calls can be made
# to the "get_org_devices_availabilities_change_history" function to get
# perpetual changes across the org since the last call to this function.
def get_org_devices_availabilities(org_id: str):
    try:
        response = MERAKI_DASHBOARD.organizations.getOrganizationDevicesAvailabilities(
            organizationId=org_id,
            total_pages='all'
        )
        cache_data(f"org_devices_availabilities_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e


# Default is over the last 24 hours.
def get_org_devices_availabilities_change_history(org_id: str):
    try:
        response = MERAKI_DASHBOARD.organizations.getOrganizationDevicesAvailabilitiesChangeHistory(
            organizationId=org_id,
            total_pages='all'
        )
        cache_data(f"org_devices_availabilities_change_history_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e


# Default is hourly interval over the last 7 days.
def get_org_wireless_devices_channel_util_by_device(org_id: str):
    try:
        response = MERAKI_DASHBOARD.wireless.getOrganizationWirelessDevicesChannelUtilizationByDevice(
            organizationId=org_id,
            total_pages='all'
        )
        cache_data(f"org_wireless_devices_channel_util_by_device_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e


def get_org_wireless_devices_ethernet_statuses(org_id: str):
    try:
        response = MERAKI_DASHBOARD.wireless.getOrganizationWirelessDevicesEthernetStatuses(
            organizationId=org_id,
            total_pages='all'
        )
        cache_data(f"org_wireless_devices_ethernet_statuses_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e


# Default is over the last 7 days.
def get_org_wireless_devices_packet_loss_by_device(org_id: str):
    try:
        response = MERAKI_DASHBOARD.wireless.getOrganizationWirelessDevicesPacketLossByDevice(
            organizationId=org_id,
            total_pages='all'
        )
        cache_data(f"org_wireless_devices_packet_loss_by_device_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e


# TODO: Find endpoint to get appliance utilization (CPU + network util) or perfScore.
# def get_org_appliance_devices_system_util_by_interval(org_id: str):
#     try:
#         response = MERAKI_DASHBOARD.organizations.getOrganizationDevicesSystemMemoryUsageHistoryByInterval(
#             organizationId=org_id,
#             total_pages='all'
#         )
#         response = MERAKI_DASHBOARD.wireless.getOrganizationWirelessDevicesSystemCpuLoadHistory(
#                     organizationId=org_id,
#                     total_pages='all'
#         )
#         response = MERAKI_DASHBOARD.switch.getOrganizationSwitchPortsUsageHistoryByDeviceByInterval(
#                             organizationId=org_id,
#                             total_pages='all'
#         )
#         cache_data(f"org_appliance_devices_system_util_by_interval_{org_id}", response)
#         return response
#     except meraki.APIError as e:
#         logger.error(f"Error fetching data from Meraki Dashboard: {e}")
#         return e


# Defaults to the last 24 hours of data.
def get_org_appliance_uplinks_usage_by_network(org_id: str):
    try:
        response = MERAKI_DASHBOARD.appliance.getOrganizationApplianceUplinksUsageByNetwork(
            organizationId=org_id,
            total_pages='all'
        )
        cache_data(f"org_appliance_uplinks_usage_by_network_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e


# Cache this infrequently as this data doesn't change much. This is a good
# function to call on startup to seed the cache or for cache misses.
def get_org_networks(org_id: str):
    try:
        response = MERAKI_DASHBOARD.organizations.getOrganizationNetworks(
            organizationId=org_id,
            total_pages='all'
        )
        cache_data(f"org_networks_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e


def get_org_switch_ports_by_switch(org_id: str):
    try:
        response = MERAKI_DASHBOARD.switch.getOrganizationSwitchPortsBySwitch(
            organizationId=org_id,
            total_pages='all'
        )
        cache_data(f"org_switch_ports_by_switch_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e


# Might need to look up history that goes as far back as 24 hours. This
# function will only give statuses over the last 5 minutes maximum.
def get_org_devices_uplinks_loss_and_latency(org_id: str):
    try:
        response = MERAKI_DASHBOARD.organizations.getOrganizationDevicesUplinksLossAndLatency(
            organizationId=org_id,
            total_pages='all'
        )
        cache_data(f"org_devices_uplinks_loss_and_latency_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e


def get_org_devices_uplinks_usage_by_network(org_id: str):
    try:
        response = MERAKI_DASHBOARD.appliance.getOrganizationApplianceUplinksUsageByNetwork(
            organizationId=org_id,
            timespan=3600,  # the last hour
            total_pages='all'
        )
        cache_data(f"org_devices_uplinks_usage_by_network_{org_id}", response)
        return response
    except meraki.APIError as e:
        logger.error(f"Error fetching data from Meraki Dashboard: {e}")
        return e


def cache_updater():
    # Define the shutdown handler function.
    shutdown_event = threading.Event()
    def shutdown_handler(signum, frame):
        logger.info("Shutdown signal received. Shutting down...")
        shutdown_event.set()

    # Register the handler for SIGTERM (and SIGINT for Ctrl+C).
    signal.signal(signal.SIGTERM, shutdown_handler)
    signal.signal(signal.SIGINT, shutdown_handler)

    # Begin the logic loop that will run until a shutdown signal is received.
    while not shutdown_event.is_set():
        # For each supported organization, cache the data.
        for org_id in MERAKI_ORG_IDS:
            # Update cache.
            get_org_appliance_uplink_status(org_id)
            get_org_wireless_ssids_statuses_by_device(org_id)
            get_org_devices_availabilities(org_id)
            get_org_devices_availabilities_change_history(org_id)
            get_org_wireless_devices_channel_util_by_device(org_id)
            
            shutdown_event.wait(timeout=1.0)  # Wait for 1 second before the next calls
            
            get_org_wireless_devices_ethernet_statuses(org_id)
            get_org_wireless_devices_packet_loss_by_device(org_id)
            get_org_appliance_uplinks_usage_by_network(org_id)
            get_org_networks(org_id)
            get_org_switch_ports_by_switch(org_id)
            
            shutdown_event.wait(timeout=1.0)  # Wait for 1 second before the next calls
            
            get_org_devices_uplinks_loss_and_latency(org_id)
            get_org_devices_uplinks_usage_by_network(org_id)

        # Wait for 1 minute to not overload the Meraki API with requests.
        # Will shutdown if a signal is received during this wait.
        shutdown_event.wait(timeout=60.0)

    logger.info("Shutdown complete. Exiting.")


if __name__ == "__main__":
    cache_updater()
