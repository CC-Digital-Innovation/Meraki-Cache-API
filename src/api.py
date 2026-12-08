import uvicorn
from fastapi import FastAPI

from cache_interface import get_cached_data


# Instatiate FastAPI app.
app = FastAPI(title="Meraki Cache API", description="API for caching Meraki data", version="1.0.0")


@app.get("/org_appliance_uplink_status")
def org_appliance_uplink_status(org_id: str):
    return get_cached_data(f"org_appliance_uplink_status_{org_id}")


@app.get("/org_wireless_ssids_statuses_by_device")
def org_wireless_ssids_statuses_by_device(org_id: str):
    return get_cached_data(f"org_wireless_ssids_statuses_by_device_{org_id}")


@app.get("/org_devices_availabilities")
def org_devices_availabilities(org_id: str):
    return get_cached_data(f"org_devices_availabilities_{org_id}")


@app.get("/org_devices_availabilities_change_history")
def org_devices_availabilities_change_history(org_id: str):
    return get_cached_data(f"org_devices_availabilities_change_history_{org_id}")


@app.get("/org_wireless_devices_channel_util_by_device")
def org_wireless_devices_channel_util_by_device(org_id: str):
    return get_cached_data(f"org_wireless_devices_channel_util_by_device_{org_id}")


@app.get("/org_wireless_devices_ethernet_statuses")
def org_wireless_devices_ethernet_statuses(org_id: str):
    return get_cached_data(f"org_wireless_devices_ethernet_statuses_{org_id}")


@app.get("/org_wireless_devices_packet_loss_by_device")
def org_wireless_devices_packet_loss_by_device(org_id: str):
    return get_cached_data(f"org_wireless_devices_packet_loss_by_device_{org_id}")


@app.get("/org_appliance_uplinks_usage_by_network")
def org_appliance_uplinks_usage_by_network(org_id: str):
    return get_cached_data(f"org_appliance_uplinks_usage_by_network_{org_id}")


@app.get("/org_networks")
def org_networks(org_id: str):
    return get_cached_data(f"org_networks_{org_id}")


@app.get("/org_switch_ports_by_switch")
def org_switch_ports_by_switch(org_id: str):
    return get_cached_data(f"org_switch_ports_by_switch_{org_id}")


@app.get("/org_devices_uplinks_loss_and_latency")
def org_devices_uplinks_loss_and_latency(org_id: str):
    return get_cached_data(f"org_devices_uplinks_loss_and_latency_{org_id}")


@app.get("/org_devices_uplinks_usage_by_network")
def org_devices_uplinks_usage_by_network(org_id: str):
    return get_cached_data(f"org_devices_uplinks_usage_by_network_{org_id}")


if __name__ == "__main__":
    uvicorn.run("api:app", host="localhost", port=8000)
