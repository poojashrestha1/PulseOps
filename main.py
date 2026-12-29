import socket
import time
import platform
import collector
import logging
import monitor
import argparse
import config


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
        default=None,
        help="Override the configured monitoring interval"
    )

    args = parser.parse_args()

    # Load configuration
    configuration = config.load_config("./config.json")

    if configuration is None:
        raise SystemExit(1)

    # Validate configuration
    if not config.validate_config(configuration):
        raise SystemExit(1)

    # Override interval if explicitly provided through CLI
    if args.interval is not None:
        if args.interval <= 0:
            parser.error("--interval must be greater than zero")

        configuration["interval"] = args.interval

    # Display startup information
    print("=================================")
    print("     PULSEOPS SYSTEM MONITOR")
    print("=================================\n")

    formatted_time = time.strftime("%Y-%m-%d %H:%M:%S")

    print(f"Hostname: {socket.gethostname()}")
    print(f"OS: {platform.system()}")
    print(f"Timestamp: {formatted_time}\n")

    # Initialize CPU sampling
    collector.cpu_usage()

    # Display memory information
    memory = collector.format_metrics(collector.memory_usage())
    collector.print_metrics("Initial Memory Status", memory)

    # Display disk information
    disk = collector.format_metrics(collector.disk_usage())
    collector.print_metrics("Initial Disk Status", disk)

    # Display uptime
    uptime = collector.uptime()

    if uptime is not None:
        print(f"Uptime: {uptime[0]}h {uptime[1]}m")
    else:
        print("Uptime: Unavailable")

    # Start continuous monitoring
    if args.watch:
        time.sleep(0.1)
        monitor.monitor(configuration)


if __name__ == "__main__":
    logging.basicConfig(
        filename="pulseops.log",
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )

    main()