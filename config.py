import json

def load_config(filepath: str) -> dict | None:
    try:
        with open(filepath, "r") as file:
            return json.load(file)
    except FileNotFoundError as e:
        print(f"Configuration file does not exist: {e}")
        return None
    except json.JSONDecodeError as e:
        print(f"File contains invalid JSON syntax: {e}")
        return None
    except PermissionError as e:
        print(f"Insufficient permission to read the file: {e}")
        return None
    except OSError as e:
        print(f"OSError: {e}")
        return None



def validate_config(config):

    # Validating configuration is a dictionary

    if not isinstance(config, dict):
        print("Configuration must be a dictionary")
        return False

    # Validating Thresholds and the metrics are dictionary and abide by additional requirements

    thresholds = config.get("thresholds")
    required_metrics = ["CPU", "Memory", "Disk"]

    if not isinstance(thresholds, dict):
        print("Thresholds must be a dictionary.")
        return False

    for metric in required_metrics:
        metric_config = thresholds.get(metric)

        if not isinstance(metric_config, dict):
            print(f"{metric} thresholds must be a dictionary.")
            return False

        warning = metric_config.get("Warning")
        critical = metric_config.get("Critical")

        for threshold in ["Warning", "Critical"]:
            value = metric_config.get(threshold)

            if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 <= value <= 100:
                print(f"{metric}: {threshold} must be a number between 0 and 100.")
                return False
        if warning >= critical:
            print(f"{metric}: Warning must be less than Critical.")
            return False

    # Validating metrics are a positive integer

    config_keys = ["interval", "consecutive_critical", "consecutive_healthy"]

    for key in config_keys:

        value = config.get(key)

        if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
            print(f"{key} must be a positive integer.")
            return False

    return True
