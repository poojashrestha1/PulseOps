from config import load_config, validate_config
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

# 1. Valid configuration loads successfully
valid_config = load_config("./config.json")
assert isinstance(valid_config, dict)
assert validate_config(valid_config) is True
print("PASS: Valid configuration")


with TemporaryDirectory() as directory:

    # 2. Missing configuration file is handled
    missing_file = Path(directory) / "missing.json"
    assert load_config(str(missing_file)) is None
    print("PASS: Missing configuration file")

    # 3. Malformed JSON is handled
    invalid_file = Path(directory) / "invalid.json"
    invalid_file.write_text('{"interval": 5,')
    assert load_config(str(invalid_file)) is None
    print("PASS: Malformed JSON")


# 4. Missing required field is detected
data = deepcopy(valid_config)
del data["interval"]
assert validate_config(data) is False
print("PASS: Missing required field")


# 5. Negative monitoring interval is rejected
data = deepcopy(valid_config)
data["interval"] = -5
assert validate_config(data) is False
print("PASS: Negative monitoring interval")


# 6. Warning threshold above critical is rejected
data = deepcopy(valid_config)
data["thresholds"]["CPU"]["Warning"] = 95
data["thresholds"]["CPU"]["Critical"] = 90
assert validate_config(data) is False
print("PASS: Warning above Critical")


# 7. Threshold above 100 is rejected
data = deepcopy(valid_config)
data["thresholds"]["CPU"]["Critical"] = 110
assert validate_config(data) is False
print("PASS: Threshold above 100")


# 8. Boolean threshold is rejected
data = deepcopy(valid_config)
data["thresholds"]["CPU"]["Warning"] = True
assert validate_config(data) is False
print("PASS: Boolean threshold")


# 9. Zero recovery count is rejected
data = deepcopy(valid_config)
data["consecutive_healthy"] = 0
assert validate_config(data) is False
print("PASS: Zero recovery count")


print("\nAll 9 tests passed successfully.")