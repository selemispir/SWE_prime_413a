# Task 2 — Multi-Agent Python Tutor

## 1. Introduction

The goal of this project is to develop a multi-agent AI system that helps beginner students learn Python programming.

The system uses three local language models. Each model has a different responsibility: planning, teaching, or verification.

The application was implemented in Python, using Ollama for local model inference and Docker for an isolated Python environment.

## 2. Technical Requirements (ToR)

The application is designed for beginner Python students.

### Functional Requirements

- Accept Python questions through a terminal interface.
- Create a learning plan.
- Generate explanations and Python examples.
- Verify generated answers.
- Detect selected mistakes using Python tools.
- Allow one answer revision after failed validation.
- Save accepted answers in memory.
- Record model execution information.
- Associate model calls with trace identifiers.
- Generate local alerts for model errors and slow responses.

### Non-Functional Requirements

- Use local, open-source language models.
- Keep the implementation relatively simple.
- Support reproducible Python dependencies through Docker.
- Avoid saving answers that fail the implemented checks.
- Keep local memory and monitoring files out of GitHub.
- Provide documentation and reproducible tests.

The application is intended as an educational prototype, not a production-ready learning platform.

## 3. Technologies

| Technology | Purpose |
|---|---|
| Python 3.13 | Application development |
| Ollama | Local language model inference |
| Qwen3 1.7B | Planner Agent |
| Llama 3.2 1B | Tutor Agent |
| Gemma 3 1B | Verifier Agent |
| Docker | Isolated Python environment |
| JSON | Application memory and evaluation results |
| JSONL | Monitoring and alert logs |
| Git and GitHub | Version control |
| Mermaid | Architecture diagrams |

## 4. LLM Selection

Three local language models were installed and tested.

### Qwen3 1.7B

Used for the Planner Agent.

Its responsibility is to understand a student's question and generate a short learning plan.

### Llama 3.2 1B

Used for the Tutor Agent.

Its responsibility is to explain Python concepts and generate simple code examples.

### Gemma 3 1B

Used for the Verifier Agent.

Its responsibility is to review the Tutor's answer and return a PASS or FAIL decision.

### Selection Criteria

The main selection criteria were:

1. Ability to run locally.
2. Compatibility with Ollama.
3. Relatively small model size.
4. Response speed on the available hardware.
5. Ability to perform the assigned agent task.
6. Simplicity of integration.

All three models were tested locally, but a large-scale, controlled comparison was not performed. The current model assignments are practical choices rather than a scientifically established ranking of the models.

## 5. Inference Engine Selection

Several inference options were considered.

| Engine | Advantages | Limitations |
|---|---|---|
| Ollama | Simple installation and Python integration | Less control over advanced inference infrastructure |
| llama.cpp | Efficient local inference and configuration flexibility | More manual setup may be needed |
| vLLM | Designed for high-throughput model serving | More complex infrastructure requirements |

### Selected Engine: Ollama

Ollama was selected because it was easy to configure and supported the three local models used in the project.

It also allowed the application to communicate with models through a consistent Python interface.

The alternative engines were reviewed conceptually but were not benchmarked.

## 6. Multi-Agent Architecture

The project uses three agents in one integrated workflow.

### Planner Agent

Receives the student's question and generates a learning plan.

Model: **qwen3:1.7b**

### Tutor Agent

Uses the question, learning plan, and teaching instructions to generate an answer.

Model: **llama3.2:1b**

### Verifier Agent

Reviews the answer and returns a PASS or FAIL decision.

Model: **gemma3:1b**

### Workflow

1. The student submits a Python question.
2. The Planner creates a learning plan.
3. The Tutor generates an explanation.
4. The Verifier reviews the answer.
5. Python tools perform additional checks.
6. If validation fails, the Tutor can revise the answer once.
7. The revised answer is checked again.
8. Accepted answers are stored in memory.
9. The student receives the final answer or an unverified-draft warning.

The architecture uses sequential agent orchestration.

Detailed C4 and sequence diagrams are available in `ARCHITECTURE.md`.

## 7. Model Routing

The `model_router.py` file maps each agent to its assigned language model.

The current routing configuration is static:

- Planner → Qwen3 1.7B
- Tutor → Llama 3.2 1B
- Verifier → Gemma 3 1B

Using small local models can reduce computational requirements compared with larger alternatives.

However, the system does not currently implement dynamic routing based on task difficulty, measured cost, or model performance.

Dynamic routing is a possible future improvement.

## 8. Agent Framework Decision

The system was implemented using Python functions instead of a dedicated