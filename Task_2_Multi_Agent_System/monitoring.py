
import json
import time
from datetime import datetime, timezone
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "monitoring.jsonl"


def save_log(agent, model, duration, status):
    log = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "agent": agent,
        "model": model,
        "duration_seconds": round(duration, 2),
        "status": status
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(log) + "\n")


def monitor_agent(agent, model, function):
    start = time.perf_counter()

    try:
        result = function()
        duration = time.perf_counter() - start

        save_log(agent, model, duration, "success")
        return result

    except Exception:
        duration = time.perf_counter() - start
        save_log(agent, model, duration, "error")
        raise


if __name__ == "__main__":
    def example_task():
        return "Test completed"

    result = monitor_agent(
        "planner",
        "qwen3:1.7b",
        example_task
    )

    print(result)
    print("Monitoring log saved.")
