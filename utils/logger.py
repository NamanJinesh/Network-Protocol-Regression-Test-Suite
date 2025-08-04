import json
import time
import os

def log_result(test_name, data):
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    file_path = os.path.join("logs", f"{test_name}_{timestamp}.json")
    with open(file_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Result saved: {file_path}")
