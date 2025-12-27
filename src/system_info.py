# src/system_info.py

import platform
import psutil

def get_device_details():
    system_info = {
        "OS": platform.system(),
        "OS Version": platform.version(),
        "Machine": platform.machine(),
        "Processor": platform.processor(),
        "Architecture": platform.architecture(),
        "Python Version": platform.python_version(),
    }

    # Memory and CPU usage
    memory_info = psutil.virtual_memory()
    cpu_info = psutil.cpu_percent(interval=1)

    system_info["Total Memory"] = memory_info.total
    system_info["Available Memory"] = memory_info.available
    system_info["Used Memory"] = memory_info.used
    system_info["CPU Usage"] = cpu_info

    # Disk Usage
    disk_info = psutil.disk_usage('/')
    system_info["Total Disk Space"] = disk_info.total
    system_info["Used Disk Space"] = disk_info.used
    system_info["Free Disk Space"] = disk_info.free

    # Battery Info (if available)
    battery = psutil.sensors_battery()
    if battery:
        system_info["Battery Percentage"] = battery.percent
        system_info["Power Plugged In"] = battery.power_plugged
    else:
        system_info["Battery Info"] = "No battery information available."

    # Network Info
    network_info = psutil.net_if_addrs()
    system_info["Network Info"] = network_info

    return system_info
