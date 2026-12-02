import uvicorn
from fastapi import FastAPI

from src.cache_interface import get_cached_data


# Instatiate FastAPI app.
app = FastAPI(title="Meraki Cache API", description="API for caching Meraki data", version="1.0.0")


@app.get("/org_appliance_uplink_status")
def org_appliance_uplink_status():
    return get_cached_data("org_appliance_uplink_status")


@app.get("/org_wireless_ssids_statuses_by_device")
def org_wireless_ssids_statuses_by_device():
    return get_cached_data("org_wireless_ssids_statuses_by_device")


@app.get("/org_devices_availabilities")
def org_devices_availabilities():
    return get_cached_data("org_devices_availabilities")


@app.get("/org_devices_availabilities_change_history")
def org_devices_availabilities_change_history():
    return get_cached_data("org_devices_availabilities_change_history")


@app.get("/org_wireless_devices_channel_util_by_device")
def org_wireless_devices_channel_util_by_device():
    return get_cached_data("org_wireless_devices_channel_util_by_device")


@app.get("/org_wireless_devices_ethernet_statuses")
def org_wireless_devices_ethernet_statuses():
    return get_cached_data("org_wireless_devices_ethernet_statuses")


@app.get("/org_wireless_devices_packet_loss_by_device")
def org_wireless_devices_packet_loss_by_device():
    return get_cached_data("org_wireless_devices_packet_loss_by_device")


@app.get("/org_appliance_uplinks_usage_by_network")
def org_appliance_uplinks_usage_by_network():
    return get_cached_data("org_appliance_uplinks_usage_by_network")


@app.get("/org_networks")
def org_networks():
    return get_cached_data("org_networks")


@app.get("/org_switch_ports_by_switch")
def org_switch_ports_by_switch():
    return get_cached_data("org_switch_ports_by_switch")


@app.get("/org_devices_uplinks_loss_and_latency")
def org_devices_uplinks_loss_and_latency():
    return get_cached_data("org_devices_uplinks_loss_and_latency")


@app.get("/org_devices_uplinks_usage_by_network")
def org_devices_uplinks_usage_by_network():
    return get_cached_data("org_devices_uplinks_usage_by_network")


if __name__ == "__main__":
    uvicorn.run("src.api:app", host="localhost", port=8000)
