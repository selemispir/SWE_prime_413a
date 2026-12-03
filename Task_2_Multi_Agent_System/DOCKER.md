
# Docker Deployment — Multi-Agent Python Tutor

## 1. Project Overview

This project is a multi-agent AI system that teaches
Python programming to beginner students.

The system uses three local language models:

- Qwen3 1.7B — Planner Agent
- Llama 3.2 1B — Tutor Agent
- Gemma 3 1B — Verifier Agent

The Python application runs inside Docker.
Ollama runs locally on the host computer.

## 2. Technologies

- Python 3.13
- Docker Desktop
- Ollama
- Docker Volumes
- JSON and JSONL
- Python monitoring and validation tools

## 3. Requirements

Install Docker Desktop and Ollama.

Download the models:

```bash
ollama pull qwen3:1.7b
ollama pull llama3.2:1b
ollama pull gemma3:1b
```

Make sure Docker and Ollama are running.

## 4. Build Docker Image

Run this command from the repository root:

```bash
docker build -t multi-agent-python-tutor ./Task_2_Multi_Agent_System
```

The Dockerfile creates an isolated Python environment,
installs the required dependencies, and copies
the application files into the image.

The application runs as a non-root user.

## 5. Ollama Connection

The container connects to Ollama using:

http://host.docker.internal:11434

This address is used with Docker Desktop
to access a service running on the host.

Test the connection:

```bash
docker run --rm \
  -e OLLAMA_HOST=http://host.docker.internal:11434 \
  multi-agent-python-tutor \
  python -c 'import ollama; print([m.model for m in ollama.list().models])'
```

The output should contain the three required models.

## 6. Persistent Storage

A Docker named volume stores application data.

Volume name:

multi-agent-tutor-data

The following files are stored persistently:

- memory.json
- monitoring.jsonl
- monitoring_alerts.jsonl

The docker-entrypoint.sh script connects these
files to the /data directory inside the container.

The volume remains available after the container
is removed using --rm.

## 7. Run the Application

Use this command:

```bash
docker run --rm -it \
  -v multi-agent-tutor-data:/data \
  -e OLLAMA_HOST=http://host.docker.internal:11434 \
  multi-agent-python-tutor
```

Example question:

What is a for loop in Python?

Type exit to close the application.

## 8. Multi-Agent Workflow

The application follows this workflow:

1. The student asks a Python question.
2. Planner Agent creates a learning plan.
3. Tutor Agent generates an explanation.
4. Verifier Agent reviews the explanation.
5. Python validation tools check the answer.
6. If necessary, Tutor Agent revises the answer.
7. The corrected answer is checked again.
8. Accepted answers are stored in memory.

## 9. Monitoring

The monitoring system records:

- Timestamp
- Trace ID
- Span ID
- Agent name
- Model name
- Execution duration
- Success or error status

Monitoring data is stored in monitoring.jsonl.

## 10. Tracing

Each student question receives a trace_id.

All model calls belonging to the same question
share that trace_id.

Each model call also receives a unique span_id.

This allows us to identify which agents
participated in a particular workflow.

The current implementation uses lightweight
application-level tracing.

It is not a distributed tracing platform.

## 11. Alerting

The application supports two basic alert types.

Error Alert:
Generated when a monitored model call raises
an exception.

Slow Response Alert:
Generated when a monitored model call takes
longer than 10 seconds.

Alerts are saved to monitoring_alerts.jsonl.

Alerts are stored locally.
No email or external notification service is configured.

## 12. Test Monitoring and Alerting

Run a monitoring test inside Docker:

```bash
docker run --rm \
  -v multi-agent-tutor-data:/data \
  multi-agent-python-tutor \
  python monitoring.py
```

This test creates a simulated model-call error
to verify the alert logging mechanism.

Check the persistent alert file:

```bash
docker run --rm \
  -v multi-agent-tutor-data:/data \
  multi-agent-python-tutor \
  python -c 'from pathlib import Path; p=Path("/data/monitoring_alerts.jsonl"); print("Alert exists:", p.exists()); print("Records:", len(p.read_text().splitlines()) if p.exists() else 0)'
```

## 13. Testing and Evaluation

The system includes:

- test_models.py
- test_router.py
- test_workflow.py
- evaluate.py
- evaluate_full.py
- logic_checks.py

The evaluation system measures workflow acceptance,
keyword coverage, revision usage, and response time.

Acceptance does not guarantee factual correctness.

## 14. Isolation and Limitations

Docker isolates the Python application environment
from the host Python installation.

However, Ollama still runs on the host computer.

The implementation does not provide complete
isolation of the language model service.

Docker was selected because it is easy to reproduce,
relatively lightweight, and suitable for this project.

A virtual environment only isolates Python dependencies.
A virtual machine provides stronger operating-system
isolation but usually requires more resources.

The current monitoring and alerting features are
local and lightweight.

The validation tools cannot detect every factual
or logical error.

## 15. Conclusion

The Multi-Agent Python Tutor was successfully
built and executed inside Docker.

The application connected to three local Ollama
models and completed a multi-agent workflow.

Persistent Docker storage was verified for
memory, monitoring logs, and alert logs.

The application also includes tracing and
basic file-based alerting.
