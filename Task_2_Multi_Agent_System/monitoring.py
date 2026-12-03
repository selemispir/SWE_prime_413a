
import json
import time
import uuid

from contextlib import contextmanager
from contextvars import ContextVar
from datetime import datetime, timezone
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

LOG_FILE = BASE_DIR / "monitoring.jsonl"
ALERT_FILE = BASE_DIR / "monitoring_alerts.jsonl"

SLOW_THRESHOLD_SECONDS = 10.0

CURRENT_TRACE = ContextVar(
    "current_trace",
    default=None
)


def current_time():
    return datetime.now(timezone.utc).isoformat()


def write_jsonl(path, data):
    with open(path, "a", encoding="utf-8") as file:
        file.write(
            json.dumps(data, ensure_ascii=False) + "\n"
        )


@contextmanager
def workflow_trace():
    trace_id = uuid.uuid4().hex[:12]
    token = CURRENT_TRACE.set(trace_id)

    try:
        yield trace_id
    finally:
        CURRENT_TRACE.reset(token)


def save_log(agent, model, duration, status,
             error_type=None):

    trace_id = CURRENT_TRACE.get()

    if trace_id is None:
        trace_id = uuid.uuid4().hex[:12]

    log = {
        "timestamp": current_time(),
        "trace_id": trace_id,
        "span_id": uuid.uuid4().hex[:12],
        "agent": agent,
        "model": model,
        "duration_seconds": round(duration, 3),
        "status": status
    }

    if error_type:
        log["error_type"] = error_type

    write_jsonl(LOG_FILE, log)

    return log


def save_alert(log, reason, severity="warning"):
    alert = {
        "timestamp": current_time(),
        "trace_id": log["trace_id"],
        "span_id": log["span_id"],
        "agent": log["agent"],
        "model": log["model"],
        "severity": severity,
        "reason": reason,
        "duration_seconds": log["duration_seconds"]
    }

    write_jsonl(ALERT_FILE, alert)

    print(
        f"[ALERT] {log['agent']}: {reason}"
    )


def monitor_agent(agent, model, function):
    start = time.perf_counter()

    try:
        result = function()

    except Exception as error:
        duration = time.perf_counter() - start

        log = save_log(
            agent,
            model,
            duration,
            "error",
            error_type=type(error).__name__
        )

        save_alert(
            log,
            f"Model call failed: {type(error).__name__}",
            severity="error"
        )

        raise

    duration = time.perf_counter() - start

    log = save_log(
        agent,
        model,
        duration,
        "success"
    )

    if duration > SLOW_THRESHOLD_SECONDS:
        save_alert(
            log,
            f"Slow model response: {duration:.2f} seconds"
        )

    return result


if __name__ == "__main__":

    print("--- Monitoring and Tracing Test ---")

    with workflow_trace() as trace_id:
        print("Trace ID:", trace_id)

        result = monitor_agent(
            "demo",
            "mock-model",
            lambda: "Test successful"
        )

        print("Success test:", result)

        def example_error():
            raise RuntimeError("Simulated error")

        try:
            monitor_agent(
                "demo",
                "mock-model",
                example_error
            )

        except RuntimeError:
            print("Error alert test: PASSED")

    print("\nMonitoring and alert logs saved.")
