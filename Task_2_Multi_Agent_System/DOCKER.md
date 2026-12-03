
# Docker Deployment

## Project

Multi-Agent Python Tutor

This project uses three local language models
to teach beginner students Python programming.

The application runs inside a Docker container.
Ollama runs on the host computer.

## Technologies

- Python 3.13
- Docker
- Ollama
- Qwen3 1.7B
- Llama 3.2 1B
- Gemma 3 1B

## Architecture

The system contains three agents:

1. Planner Agent creates a learning plan.
2. Tutor Agent generates a Python explanation.
3. Verifier Agent reviews the explanation.

Python validation tools provide additional checks.

## Requirements

Before running the project, install:

- Docker Desktop
- Ollama

Download the required Ollama models:

```bash
ollama pull qwen3:1.7b
ollama pull llama3.2:1b
ollama pull gemma3:1b
```

Make sure Ollama and Docker Desktop are running.

## Build Docker Image

From the repository root, run:

```bash
docker build -t multi-agent-python-tutor ./Task_2_Multi_Agent_System
```

## Test Ollama Connection

```bash
docker run --rm \
  -e OLLAMA_HOST=http://host.docker.internal:11434 \
  multi-agent-python-tutor \
  python -c 'import ollama; print([m.model for m in ollama.list().models])'
```

Expected models:

- qwen3:1.7b
- llama3.2:1b
- gemma3:1b

## Run the Application

```bash
docker run --rm -it \
  -e OLLAMA_HOST=http://host.docker.internal:11434 \
  multi-agent-python-tutor
```

Example question:

What is a variable in Python?

Type exit to close the application.

## Docker Test Results

The Docker image was built successfully.

The container connected to Ollama running
on the host computer.

All three agents were invoked successfully.

The application also demonstrated:

- Answer verification
- Tutor revision after failed verification
- Python validation checks
- Saving an accepted answer to memory

## Limitations

The current Docker setup uses temporary container
storage. Memory and monitoring files created inside
the container are not preserved after a container
started with --rm is removed.

Ollama runs outside Docker on the host computer.

The rule-based validation tools cover only
selected types of mistakes.

The Verifier Agent can make incorrect decisions.
Therefore, PASS does not guarantee factual accuracy.

## Conclusion

Docker provides a reproducible Python environment
for the Multi-Agent Python Tutor.

The local Ollama service provides language model
inference for the three agents.
