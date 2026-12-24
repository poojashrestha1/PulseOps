THRESHOLDS = {
    "CPU": {
        "Warning": 70,
        "Critical": 90
    },
    "Memory": {
        "Warning": 75,
        "Critical": 90
    },
    "Disk": {
        "Warning": 80,
        "Critical": 95
    }
}


def evaluate_metric(metric_name, value, thresholds):

    # Validate metric name
    if metric_name not in thresholds:
        return "UNKNOWN"

    # Validate data type
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return "UNKNOWN"

    # Validate utilization range
    if not 0 <= value <= 100:
        return "UNKNOWN"

    # Retrieve thresholds
    warning = thresholds[metric_name]["Warning"]
    critical = thresholds[metric_name]["Critical"]

    # Evaluate severity
    if value >= critical:
        return "CRITICAL"
    elif value >= warning:
        return "WARNING"
    else:
        return "HEALTHY"


'''Requirements:
- If any metric is CRITICAL, the overall status is CRITICAL.
- Otherwise, if any metric is UNKNOWN, the overall status is UNKNOWN.
- Otherwise, if any metric is WARNING, the overall status is WARNING.
- If all metrics are HEALTHY, the overall status is HEALTHY.
An unavailable metric should never silently be treated as healthy.'''

def evaluate_system(metrics, thresholds):

    has_unknown = False
    has_warning = False

    for metric_name in thresholds:
        value = metrics.get(metric_name)

        individual_evaluation = evaluate_metric(metric_name, value, thresholds)

        if  individual_evaluation == "CRITICAL":
            return "CRITICAL"
        elif individual_evaluation == "UNKNOWN":
             has_unknown = True
        elif individual_evaluation == "WARNING" :
            has_warning = True

    if has_unknown:
        return "UNKNOWN"
    elif has_warning:
        return "WARNING"
    else:
        return "HEALTHY"

# if __name__ == "__main__":
#
#     print(evaluate_metric("CPU", 99, THRESHOLDS))
#
#     input_metrics = {
#         "CPU": 76,
#         "Memory": 99,
#         "Disk": None
#     }
#
#     print(evaluate_system(input_metrics, THRESHOLDS))
