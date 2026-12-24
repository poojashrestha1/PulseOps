import time
import collector
import alerts


# test_metrics = [
#     {"CPU": 20, "Memory": 40, "Disk": 30},
#     {"CPU": 95, "Memory": 40, "Disk": 30},
#     {"CPU": 96, "Memory": 40, "Disk": 30},
#     {"CPU": 20, "Memory": 40, "Disk": 30},
#     {"CPU": 95, "Memory": 40, "Disk": 30},
#     {"CPU": 96, "Memory": 40, "Disk": 30},
#     {"CPU": 96, "Memory": 40, "Disk": 30},
#     {"CPU": 98, "Memory": 40, "Disk": 30},
#     {"CPU": 99, "Memory": 40, "Disk": 30},
#     {"CPU": None, "Memory": 40, "Disk": 30},
#     {"CPU": 75, "Memory": 40, "Disk": 30},
#     {"CPU": 20, "Memory": 40, "Disk": 30},
#     {"CPU": 25, "Memory": 40, "Disk": 30}
# ]


def monitor(interval=5):
    # Start continuous monitoring
    # Collect fresh metrics
    # Evaluate system health
    # Display results
    # Wait before the next iteration
    # Handle graceful shutdown

    count = 0
    alert_active = False

    print("PulseOps monitoring started.")
    print(f"Monitoring interval: {interval} seconds")

    try:
        while True:
        # for data in test_metrics: # for test purposes

            # Collect fresh metrics
            data = collector.collect_metrics()

            # Evaluate overall system health
            status = alerts.evaluate_system(data, alerts.THRESHOLDS)

            # Display metrics
            print("\n" + "-" * 40)
            print("Timestamp:", time.strftime("%Y-%m-%d %H:%M:%S"))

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

            # Trigger alert after three consecutive critical readings
            if count >= 3 and not alert_active:
                alert_active = True
                print("ALERT: System is in a critical state.")

            # Detect system recovery
            if status == "HEALTHY" and alert_active:
                alert_active = False
                count = 0
                print("RECOVERY: System has returned to a healthy state.")

            # Display monitoring state
            print("Critical Reading Count:", count)
            print("Alert Active:", alert_active)

            # Wait before the next collection
            time.sleep(interval)

    except KeyboardInterrupt:
        print("\nMonitoring stopped gracefully.")

