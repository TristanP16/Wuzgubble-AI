import psutil


def get_cpu_status():

    return (
        f"CPU Usage: "
        f"{psutil.cpu_percent(interval=1)}%"
    )


def get_ram_status():

    memory = psutil.virtual_memory()

    used_gb = memory.used / (1024 ** 3)
    total_gb = memory.total / (1024 ** 3)

    return (
        f"RAM Usage: "
        f"{used_gb:.1f} GB / "
        f"{total_gb:.1f} GB"
    )


def get_disk_status():

    disk = psutil.disk_usage("C:\\")

    return (
        f"Disk Usage: "
        f"{disk.percent}%"
    )

def get_system_status():

    cpu = get_cpu_status()
    ram = get_ram_status()
    disk = get_disk_status()

    return (
        f"{cpu}\n"
        f"{ram}\n"
        f"{disk}"
    )