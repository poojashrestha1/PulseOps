import psutil
import time
import logging

logger = logging.getLogger(__name__)


def cpu_usage() -> float | None:
    try:
        return psutil.cpu_percent()  # Return raw float (e.g., 12.5) instead of "12.50%"
    except (psutil.Error, OSError) as e:
        logger.error("Collection failed: %s", e)
        return None

def memory_usage():
    try:
        memory = psutil.virtual_memory()
        return memory
    except (psutil.Error, OSError) as e:
        logger.error("Collection failed: %s", e)
        return None

def disk_usage():
    try:
        disk = psutil.disk_usage('/')
        return disk
    except (psutil.Error, OSError) as e:
        logger.error("Collection failed: %s", e)
        return None

def uptime():
    try:
        boot_time = psutil.boot_time()
        current_time = time.time()
        running_time = current_time - boot_time
        hours, remainder = divmod(int(running_time), 3600)
        minutes = remainder // 60
        return hours, minutes
    except (psutil.Error, OSError) as e:
        logger.error("Collection failed: %s", e)
        return None

gib = 1024 ** 3
def format_metrics(stats) -> dict[str, str | float]:
    if stats is None:
        return {
            "total": "N/A",
            "used": "N/A",
            "usage": "N/A"
        }
    else:
        return {
            "total": f"{stats.total/gib:.2f} GiB",
            "used": f"{stats.used/ gib:.2f} GiB",
            "usage": f"{stats.percent:.2f}%"
        }

def print_metrics(title: str, info: dict[str, str]) -> None:
    print(f"{title}:\n Total: {info['total']}\n Used: {info['used']}\n Usage: {info['usage']}\n")


def collect_metrics():
    cpu = cpu_usage()
    memory = memory_usage()
    disk = disk_usage()

    return {
        "CPU": cpu,
        "Memory": memory.percent if memory is not None else None,
        "Disk": disk.percent if disk is not None else None
    }








