
import json
from collections import defaultdict
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "monitoring.jsonl"


def analyze_logs():
    if not LOG_FILE.exists():
        print("No monitoring logs found.")
        return

    results = defaultdict(
        lambda: {"calls": 0, "success": 0, "total_time": 0.0}
    )

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue

            log = json.loads(line)

            agent = log["agent"]
            results[agent]["calls"] += 1

            if log["status"] == "success":
                results[agent]["success"] += 1
                results[agent]["total_time"] += log["duration_seconds"]

    print("\n--- Monitoring Report ---")

    for agent, data in results.items():
        calls = data["calls"]
        success = data["success"]

        success_rate = (success / calls) * 100

        average_time = (
            data["total_time"] / success
            if success > 0 else 0
        )

        print(f"\nAgent: {agent}")
        print(f"Total calls: {calls}")
        print(f"Successful calls: {success}")
        print(f"Success rate: {success_rate:.1f}%")
        print(f"Average successful call time: {average_time:.2f} seconds")


if __name__ == "__main__":
    analyze_logs()
