
# Multi-Agent Python Tutor — Architecture

## 1. Project Overview

This project is a local multi-agent tutoring system.

The system helps beginner students learn Python.
It uses three language models through Ollama.

The agents work together to create, explain,
and verify educational answers.

## 2. Agents and Models

| Agent | Model | Responsibility |
|---|---|---|
| Planner | Qwen3 1.7B | Creates a learning plan |
| Tutor | Llama 3.2 1B | Explains Python topics |
| Verifier | Gemma 3 1B | Reviews the answer |

The models are selected by model_router.py.

## 3. C4 Level 1 — System Context

```mermaid
flowchart TD
    Student["Student"]
    System["Multi-Agent Python Tutor"]
    Ollama["Local Ollama Service"]

    Student -->|"Python question"| System
    System -->|"Final answer"| Student
    System <-->|"Model requests and responses"| Ollama
```

The student interacts with the system through
a terminal application.

Ollama runs the language models locally.

## 4. C4 Level 2 — Containers and Components

```mermaid
flowchart TD
    User["Student"]
    Main["Python Application - main.py"]

    Planner["Planner Agent"]
    Tutor["Tutor Agent"]
    Verifier["Verifier Agent"]

    Router["Model Router"]
    Ollama["Ollama Local Models"]

    Prompts["System Prompt Files"]
    Skills["Python Teaching Skill"]

    Tools["Python Validation Tools"]
    Memory["Memory - JSON"]
    Logs["Monitoring - JSONL"]

    User --> Main

    Main --> Planner
    Main --> Tutor
    Main --> Verifier

    Planner --> Router
    Tutor --> Router
    Verifier --> Router

    Router <--> Ollama

    Prompts --> Planner
    Prompts --> Tutor
    Prompts --> Verifier

    Skills --> Tutor

    Main --> Tools
    Main <--> Memory
    Router --> Logs

    Main --> User
```

The main.py file controls the workflow.

The model router chooses the model for each agent.
Monitoring records model-call information.

## 5. Sequence Diagram

```mermaid
sequenceDiagram
    actor Student
    participant App as Main Application
    participant Memory
    participant Planner
    participant Tutor
    participant Verifier
    participant Tools as Validation Tools

    Student->>App: Ask Python question
    App->>Memory: Retrieve relevant history
    Memory-->>App: Previous context

    App->>Planner: Create learning plan
    Planner-->>App: Learning plan

    App->>Tutor: Question and plan
    Tutor-->>App: Draft answer

    App->>Verifier: Review answer
    Verifier-->>App: PASS or FAIL

    App->>Tools: Check answer
    Tools-->>App: Validation results

    alt All checks pass
        App->>Memory: Save answer
        App-->>Student: Final answer
    else A check fails
        App->>Tutor: Feedback and revision request
        Tutor-->>App: Revised answer

        App->>Verifier: Review revised answer
        Verifier-->>App: PASS or FAIL

        App->>Tools: Validate revised answer
        Tools-->>App: Validation results

        alt All checks pass
            App->>Memory: Save answer
            App-->>Student: Final answer
        else Verification fails again
            App-->>Student: Unverified draft with warning
        end
    end
```

## 6. Memory

Short-term memory stores recent interactions
during the current program session.

Long-term memory stores interactions in memory.json.

The application uses previous conversations
when it detects a follow-up question.

Only answers that pass the implemented checks
are saved to memory.

## 7. Verification Tools

The project uses two verification approaches.

### LLM-Based Verification

Gemma 3 reviews the Tutor's answer and
returns PASS or FAIL.

### Rule-Based Verification

Python tools check:

- Forbidden variable names
- Requested topics
- Python syntax in code examples
- Basic answer structure
- Some numerical while-loop explanations

These checks have limitations.
They cannot guarantee that every answer is correct.

The Tutor can revise an answer once
after a failed verification.

## 8. Monitoring

The monitoring system records:

- Timestamp
- Agent name
- Model name
- Response duration
- Technical success or error status

Monitoring results are stored in monitoring.jsonl.

The monitoring system measures model execution,
not factual correctness.

## 9. Evaluation

The evaluation system uses five beginner
Python questions.

It measures:

- Keyword coverage
- Verifier decisions
- Response duration

The initial evaluation produced:

- 5 completed tests
- 4 Verifier PASS results
- 100% average keyword coverage

These are preliminary results, not a
guarantee of technical accuracy.

## 10. Current Limitations

- LLM verification can miss factual mistakes.
- Some logic checks do not support all explanations.
- Memory uses JSON rather than a database.
- The system has a maximum of one revision attempt.
- The agent workflow currently runs sequentially.
- Docker deployment is not yet implemented.
- Advanced tracing and alerting are not yet implemented.

## 11. Planned Improvements

- Docker containerization
- More evaluation test cases
- Better memory retrieval
- More advanced monitoring and tracing
- Improved automated validation
- More reliable agent orchestration
