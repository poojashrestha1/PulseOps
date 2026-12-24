import socket
import time
import platform
import collector
import logging
import monitor
import argparse


def main():

    # Parse command-line arguments

    parser = argparse.ArgumentParser(
        description="PulseOps System Monitor"
    )

    parser.add_argument(
        "--watch",
        action="store_true",
        help="Enable continuous monitoring"
    )

    parser.add_argument(
        "--interval",
        type=int,
        help="Monitoring interval in seconds (default: 5)",
        default=5
    )

    args = parser.parse_args()

    if args.interval <= 0:
        parser.error("--interval must be greater than zero")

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
    if args.watch:
        time.sleep(0.1)
        monitor.monitor(args.interval)


if __name__ == "__main__":
    logging.basicConfig(
        filename="pulseops.log",
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    main()