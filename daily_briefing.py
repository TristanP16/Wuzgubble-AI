from tasks import get_tasks
from tasks import get_completed_tasks

from system_monitor import (
    get_cpu_status,
    get_ram_status,
    get_disk_status
)


def get_daily_briefing():

    active_tasks = len(
        get_tasks()
    )

    completed_tasks = len(
        get_completed_tasks()
    )

    cpu = get_cpu_status()

    ram = get_ram_status()

    disk = get_disk_status()

    briefing = (
        f"Good day Tristan.\n\n"
        f"Active Tasks: {active_tasks}\n"
        f"Completed Tasks: {completed_tasks}\n\n"
        f"{cpu}\n"
        f"{ram}\n"
        f"{disk}\n\n"
        f"Ready for today's work, Tristan."
    )

    return briefing