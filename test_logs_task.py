import json

def run_test_logs_task(config_path):
    with open(config_path, "r") as f:
        config = json.load(f)
    print(f"Running task: {config['task_name']}")
    print(f"Source: {config['source']}")

if __name__ == "__main__":
    run_test_logs_task("config.json")