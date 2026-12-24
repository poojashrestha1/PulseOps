import socket
import time
import platform
import collector
import logging
import monitor


def main():
    print("=================================")
    print("     PULSEOPS SYSTEM MONITOR")
    print("=================================\n")

    formatted_time = time.strftime("%Y-%m-%d %H:%M:%S")

    print(f"Hostname: {socket.gethostname()}")
    print(f"OS: {platform.system()}")
    print(f"Timestamp: {formatted_time}\n")

    # Initial memory information
    memory = collector.format_metrics(collector.memory_usage())
    collector.print_metrics("Initial Memory Status", memory)

    # Initial disk information
    disk = collector.format_metrics(collector.disk_usage())
    collector.print_metrics("Initial Disk Status", disk)

    # Initial uptime
    uptime = collector.uptime()

    if uptime is not None:
        print(f"Uptime: {uptime[0]}h {uptime[1]}m")
    else:
        print("Uptime: Unavailable")

    # Start continuous monitoring
    monitor.monitor()


if __name__ == "__main__":
    logging.basicConfig(
        filename="pulseops.log",
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    main()