import time
import collector
import alerts
import socket
import storage
import logging

logger = logging.getLogger(__name__)


def monitor(config):

    # Extract configuration settings
    interval = config["interval"]
    thresholds = config["thresholds"]
    consecutive_critical = config["consecutive_critical"]
    consecutive_healthy = config["consecutive_healthy"]
    hostname = socket.gethostname()

    # Initialize monitoring state
    count = 0
    healthy_count = 0
    alert_active = False

    print("PulseOps monitoring started.")
    print(f"Monitoring interval: {interval} seconds")

    try:
        while True:

            # Collect fresh metrics
            data = collector.collect_metrics()

            # Evaluate overall system health
            status = alerts.evaluate_system(data, thresholds)

            # Display metrics
            print("\n" + "-" * 40)
            timestamp =  time.strftime("%Y-%m-%d %H:%M:%S")
            print("Timestamp:",timestamp)

            for metric_name, value in data.items():
                if value is None:
                    print(f"{metric_name}: N/A")
                else:
                    print(f"{metric_name}: {value}%")

            print("System Status:", status)

            # Update critical reading counter
            if status == "CRITICAL":
                count += 1
            elif not alert_active:
                count = 0

            # Trigger alert
            if count >= consecutive_critical and not alert_active:
                alert_active = True
                print("ALERT: System is in a critical state.")

            # Track consecutive healthy readings
            if alert_active:
                if status == "HEALTHY":
                    healthy_count += 1
                else:
                    healthy_count = 0

                # Detect system recovery
                if healthy_count >= consecutive_healthy:
                    alert_active = False
                    count = 0
                    healthy_count = 0
                    print("RECOVERY: System has returned to a healthy state.")

            # Display monitoring state
            print("Critical Reading Count:", count)
            print("Healthy Reading Count:", healthy_count)
            print("Alert Active:", alert_active)

            record = {
                "Timestamp": timestamp,
                "Hostname": hostname,
                "CPU Usage": data["CPU"],
                "Memory Usage": data["Memory"],
                "Disk Usage": data["Disk"],
                "Overall Status": status
            }

            # save_metrics() returns None on success and an error message on failure.
            storage_error = storage.save_metrics(record, "./metrics.csv")

            # Display and log the error without interrupting monitoring.
            if storage_error is not None:
                print(storage_error)
                logger.error(storage_error)



            # Wait before the next collection
            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nMonitoring stopped gracefully.")