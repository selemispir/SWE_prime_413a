
# Multi-Agent Python Tutor — Architecture

## 1. Project Overview

Multi-Agent Python Tutor is a local AI system
designed to help beginner students learn Python.

The system uses three different language models,
each with a specific responsibility.

The main workflow is:

Student Question
-> Planner
-> Tutor
-> Verifier and Validation Tools
-> Final Answer

If validation fails, the Tutor can revise
its answer once.

## 2. Technologies

| Technology | Purpose |
|---|---|
| Python 3.13 | Application |
| Ollama | Local LLM inference |
| Qwen3 1.7B | Planner Agent |
| Llama 3.2 1B | Tutor Agent |
| Gemma 3 1B | Verifier Agent |
| Docker | Isolated Python environment |
| JSON | Application memory |
| JSONL | Monitoring and alert logs |
| Mermaid | Architecture diagrams |

## 3. C4 Level 1 — System Context

```mermaid
flowchart TD
    Student["Student"]
    System["Multi-Agent Python Tutor"]
    Ollama["Local Ollama Service"]

    Student -->|"Python question"| System
    System -->|"Answer or warning"| Student

    System -->|"LLM requests"| Ollama
    Ollama -->|"LLM responses"| System
```

The student interacts with the application
through a terminal interface.

The application sends requests to Ollama,
which runs the three local language models.

## 4. C4 Level 2 — Container Diagram

```mermaid
flowchart TD
    Student["Student"]

    subgraph Docker["Docker Environment"]
        App["Python Application"]
    end

    subgraph Host["Host Computer"]
        Ollama["Ollama Service"]

        Qwen["Qwen3 1.7B"]
        Llama["Llama 3.2 1B"]
        Gemma["Gemma 3 1B"]

        Ollama --- Qwen
        Ollama --- Llama
        Ollama --- Gemma
    end

    subgraph Storage["Docker Named Volume"]
        Memory["memory.json"]
        Logs["monitoring.jsonl"]
        Alerts["monitoring_alerts.jsonl"]
    end

    Student <--> App
    App <-->|"host.docker.internal:11434"| Ollama

    App <--> Memory
    App --> Logs
    App --> Alerts
```

The Python application runs inside Docker.

Ollama remains on the host computer.

The application communicates with Ollama
through the host.docker.internal address
in the tested Docker Desktop environment.

The Docker named volume is configured
to preserve memory, monitoring, and alert files.

Memory and monitoring persistence were tested.
Alert persistence was verified in a separate Docker container run (2 alert records).

## 5. C4 Level 3 — Component Diagram

```mermaid
flowchart TD
    User["Student"]
    Main["main.py"]

    Planner["Planner Agent"]
    Tutor["Tutor Agent"]
    Verifier["Verifier Agent"]

    Router["model_router.py"]
    Monitor["monitoring.py"]
    Ollama["Ollama"]

    Validation["Python Validation Tools"]
    Logic["logic_checks.py"]

    Memory["memory.py"]
    Prompts["prompts/"]
    Skill["skills/python_teaching/SKILL.md"]

    User --> Main

    Main --> Memory
    Main --> Planner

    Planner --> Main
    Main --> Tutor

    Tutor --> Main
    Main --> Verifier

    Verifier --> Main

    Main --> Validation
    Validation --> Logic

    Main -->|"Optional revision"| Tutor

    Planner --> Router
    Tutor --> Router
    Verifier --> Router

    Router --> Monitor
    Monitor --> Ollama

    Prompts -.-> Planner
    Prompts -.-> Tutor
    Prompts -.-> Verifier

    Skill -.-> Tutor
```

### Component Responsibilities

**main.py**

Controls the workflow, validation,
revision attempts, and user interaction.

**model_router.py**

Maps each agent role to a local model.

The current router uses static model selection.

**memory.py**

Manages recent conversations and
persistent question-answer history.

**monitoring.py**

Records model-call duration, status,
trace identifiers, and alerts.

**logic_checks.py**

Checks selected numerical explanations
of Python while-loop conditions.

**prompts/**

Contains separate agent instructions.

**skills/**

Contains reusable teaching guidelines.

## 6. Sequence Diagram

```mermaid
sequenceDiagram
    actor Student
    participant App as Main Application
    participant Memory
    participant Planner
    participant Tutor
    participant Verifier
    participant Tools as Python Tools

    Student->>App: Ask Python question

    App->>App: Create Trace ID
    App->>Memory: Retrieve relevant context
    Memory-->>App: Context

    App->>Planner: Question and context
    Planner-->>App: Learning plan

    App->>Tutor: Question and plan
    Tutor-->>App: Draft answer

    App->>Verifier: Verify answer
    Verifier-->>App: PASS or FAIL

    App->>Tools: Validate answer
    Tools-->>App: Validation results

    alt All checks pass
        App->>Memory: Save accepted answer
        App-->>Student: Final answer
    else At least one check fails
        App->>Tutor: Feedback and revision request
        Tutor-->>App: Revised answer

        App->>Verifier: Verify revised answer
        Verifier-->>App: PASS or FAIL

        App->>Tools: Validate revised answer
        Tools-->>App: Validation results

        alt All checks pass
            App->>Memory: Save accepted answer
            App-->>Student: Final answer
        else Checks fail again
            App-->>Student: Unverified draft and warning
        end
    end
```

The system supports one revision attempt.

An answer is stored only when it passes
the implemented validation checks.

## 7. Memory Architecture

The project uses short-term and long-term memory.

### Short-Term Memory

Keeps recent interactions during the
current application session.

### Long-Term Memory

Stores accepted questions and answers
in memory.json.

### Retrieval

Previous conversation context is used
for selected follow-up questions.

This is a simple retrieval mechanism.

It does not use embeddings, vector search,
or semantic similarity.

## 8. Verification Architecture

The system combines two approaches.

### LLM-Based Verification

Gemma 3 evaluates the Tutor's answer
and returns PASS or FAIL.

### Rule-Based Verification

Python tools check:

- Certain forbidden variable names
- Requested topic keywords
- Presence of Python code examples
- Python syntax using AST
- Selected internal instruction headings
- Selected while-loop condition explanations

### Verification Limitations

A PASS decision does not guarantee
factual correctness.

AST parsing checks syntax but does not
execute generated Python code.

Some condition explanations cannot be checked.
In these cases, the logic tool returns
NOT CHECKED.

The current workflow does not automatically
reject every NOT CHECKED result.

## 9. Observability Architecture

The project provides lightweight monitoring,
tracing, and file-based alerting.

### 9.1 Metrics

The monitoring system records model-call
duration and technical success or failure.

These records can be summarized to calculate:

- Number of calls per agent
- Average response duration
- Technical success rate
- Technical error count

Evaluation scripts separately calculate:

- Workflow acceptance rate
- Keyword coverage
- Revision count
- Evaluation duration

These metrics do not directly measure
factual accuracy.

### 9.2 Logs

The system writes records to:

monitoring.jsonl

Each monitored model call produces
a structured JSON record.

### 9.3 Tracing

Each student question receives a trace_id.

Planner, Tutor, and Verifier calls belonging
to the same question share this trace_id.

Each model call receives a separate span_id.

Example:

Trace ID: cb3aadd99dc7

| Agent | Model | Duration |
|---|---|---|
| Planner | qwen3:1.7b | 1.646 s |
| Tutor | llama3.2:1b | 1.660 s |
| Verifier | gemma3:1b | 0.794 s |

These values came from a successful local test.

The implementation provides trace correlation
but not a full distributed tracing platform.

### 9.4 Alerting

Two alert types are implemented.

**Error Alert**

Created when a monitored model call
raises an exception.

**Slow Response Alert**

Created when an individual model call
takes more than 10 seconds.

Alerts are written to:

monitoring_alerts.jsonl

The current system stores alerts locally.

It does not send notifications by
email, Telegram, or other services.

## 10. Monitoring and Tracing Flow

```mermaid
flowchart TD
    Request["Student Question"]

    Trace["Create Workflow Trace ID"]

    Planner["Planner Model Call"]
    Tutor["Tutor Model Call"]
    Verifier["Verifier Model Call"]

    Monitor["Monitoring Wrapper"]

    Logs["monitoring.jsonl"]
    Alerts["monitoring_alerts.jsonl"]

    Request --> Trace

    Trace --> Planner
    Trace --> Tutor
    Trace --> Verifier

    Planner --> Monitor
    Tutor --> Monitor
    Verifier --> Monitor

    Monitor --> Logs

    Monitor -->|"Error or slow call"| Alerts
```

The monitoring wrapper records one
structured event for each model call.

The trace ID connects related events.

## 11. Docker Architecture

The Docker image contains:

- Python application
- Agent prompts
- Teaching skill files
- Validation tools
- Monitoring code
- Python dependencies

The container runs as a non-root user.

Ollama runs outside the container.

The named Docker volume stores application data.

The docker-entrypoint.sh script creates links
between application data files and /data.

This avoids losing the stored files when
a temporary container is removed.

## 12. Evaluation

The project includes five beginner Python
evaluation questions.

### Initial Evaluation

- Total tests: 5
- Verifier PASS: 4
- Average keyword coverage: 100%

### Full Workflow Evaluation

- Total tests: 5
- Completed: 5
- Accepted answers: 5
- Acceptance rate: 100%
- Tests requiring revision: 3
- Average keyword coverage: 100%
- Average duration: 4.03 seconds

The acceptance rate measures whether
answers passed the implemented checks.

It is not a factual accuracy score.

The two evaluations used different
acceptance criteria.

## 13. Testing

The system includes automated workflow tests.

The tests cover:

1. Correct answer acceptance
2. Revision after missing code
3. Rejection of unverified answers
4. Exit command behavior

All four workflow tests passed
in the latest local test.

These tests use mocked model responses.

## 14. Current Limitations

- LLM verification may miss factual mistakes.
- Some Python logic checks are incomplete.
- Model routing is static.
- Memory retrieval is simple.
- There is only one revision attempt.
- The evaluation dataset is small.
- Tracing is application-level.
- Alerts are stored locally.
- External alert delivery is not implemented.
- Ollama runs outside Docker.
- Full factual accuracy is not established.

## 15. Future Improvements

Possible improvements include:

- More comprehensive evaluation datasets
- Additional deterministic validation rules
- Safer execution tests for code examples
- Dynamic model routing
- Semantic memory retrieval
- OpenTelemetry-based distributed tracing
- External alert delivery
- Improved monitoring dashboards

## 16. Conclusion

Multi-Agent Python Tutor integrates three
local language models in one workflow.

The system uses planning, teaching,
verification, memory, validation,
monitoring, tracing, and basic alerting.

Docker provides an isolated application
environment and persistent data storage.

The project demonstrates the benefits
of agent collaboration while also showing
the limitations of LLM-generated answers.
