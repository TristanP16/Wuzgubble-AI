from daily_briefing import (
    get_daily_briefing
)

from system_monitor import (
    get_cpu_status,
    get_ram_status,
    get_disk_status,
    get_system_status
)


def handle_command(user_input):

    # Daily Briefing

    if user_input.lower() == "daily briefing":

        return get_daily_briefing()

    # CPU

    if user_input.lower() == "cpu status":

        return get_cpu_status()

    # RAM

    if user_input.lower() == "ram status":

        return get_ram_status()

    # Disk

    if user_input.lower() == "disk status":

        return get_disk_status()

    # Full System

    if user_input.lower() == "system status":

        return get_system_status()

    return None