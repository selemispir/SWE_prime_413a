# Task 2 — Multi-Agent Python Tutor

## 1. Introduction

The goal of this project is to build a multi-agent AI system that helps beginner students learn Python programming.

The system uses three different local language models. Each model has a specific responsibility: planning, teaching, or verification.

The application was developed using Python and Ollama. Docker was also used to provide a reproducible Python environment.

## 2. Project Objectives

The main objectives were:

- Build a multi-agent system with separate responsibilities.
- Use at least three local language models.
- Implement a model router.
- Create separate system prompts and a reusable teaching skill.
- Implement short-term and long-term memory.
- Add Python validation tools.
- Monitor model calls and execution times.
- Evaluate the complete workflow.
- Run the application inside Docker.

## 3. Technologies

| Technology | Purpose |
|---|---|
| Python 3.13 | Application development |
| Ollama | Running local language models |
| Qwen3 1.7B | Planner Agent |
| Llama 3.2 1B | Tutor Agent |
| Gemma 3 1B | Verifier Agent |
| JSON | Memory and evaluation results |
| JSONL | Monitoring logs |
| Docker | Containerized Python environment |
| Git and GitHub | Version control |

### Why Ollama?

I selected Ollama because it is relatively simple to install and use for a local student project.

Other inference options include llama.cpp and vLLM. Ollama was suitable for my current development environment and allowed me to connect multiple models through a Python API.

The alternatives were considered but were not benchmarked in this project.

### Agent Framework Decision

The agents are implemented using Python functions rather than a dedicated agent framework.

This makes the workflow easier to understand, test, and debug.

Frameworks such as LangGraph and CrewAI could provide more advanced orchestration in a future version.

## 4. Multi-Agent Architecture

The system contains three main agents.

### Planner Agent

The Planner Agent receives the student's Python question and creates a short learning plan.

Model: **qwen3:1.7b**

### Tutor Agent

The Tutor Agent receives the question and learning plan.

It produces a beginner-friendly explanation and a Python example.

Model: **llama3.2:1b**

### Verifier Agent

The Verifier Agent reviews the Tutor's answer and returns a PASS or FAIL decision.

Model: **gemma3:1b**

### Model Router

The `model_router.py` file maps each agent to its assigned model and sends requests to Ollama.

The current routing method is static and based on agent roles.

It does not dynamically select models according to task complexity.

### Application Workflow

1. The student asks a Python question.
2. The Planner Agent creates a learning plan.
3. The Tutor Agent generates an answer.
4. The Verifier Agent checks the answer.
5. Python tools perform additional checks.
6. If a check fails, the Tutor can revise its answer once.
7. The revised answer is checked again.
8. An accepted answer is saved to memory.

The detailed C4 and sequence diagrams are documented in `ARCHITECTURE.md`.

## 5. Prompts and Skills

Each agent has a separate prompt file in the `prompts` directory.

The teaching skill is stored in `skills/python_teaching/SKILL.md`.

This skill defines beginner-level teaching guidelines.

During testing, the Tutor sometimes copied internal skill instructions into its answer.

I added prompt restrictions and a structural validation check to detect this problem.

## 6. Memory

The application uses a simple JSON-based memory system.

**Short-term memory** keeps recent interactions during the application session.

**Long-term memory** stores accepted question-and-answer pairs in `memory.json`.

The application can retrieve previous context for follow-up questions.

This is not a semantic search system or a full RAG implementation.

For the current small educational project, JSON memory was chosen because it is simple. A larger knowledge base could benefit from embeddings and retrieval methods.

## 7. Python Validation Tools

The project combines LLM verification with Python-based checks.

The tools currently check:

- Certain forbidden variable names
- Whether requested topics are mentioned
- Whether a Python code example exists
- Python syntax using the `ast` module
- Whether a `while` question contains a `while` code example
- Selected numerical `while` condition explanations
- Certain copied internal skill headings

These tools are useful but limited.

Syntax checking does not prove that the code runs correctly or produces the expected result.

The while-loop logic checker supports only certain expressions. When it cannot analyze an explanation, it returns `NOT CHECKED`.

## 8. Monitoring

The monitoring system records model calls in `monitoring.jsonl`.

The recorded information includes:

- Timestamp
- Agent
- Model
- Execution duration
- Technical success or error status

The `analyze_monitoring.py` script can summarize monitoring data.

These metrics describe execution behavior, not educational answer quality.

Advanced distributed tracing and automatic alerting are not yet implemented.

## 9. Evaluation

I created five evaluation questions covering beginner Python topics:

1. Variables
2. For loops
3. While loops
4. Functions
5. Lists and tuples

### Initial Evaluation

The first evaluation used the Verifier Agent and keyword coverage.

| Metric | Result |
|---|---:|
| Total tests | 5 |
| Completed tests | 5 |
| Verifier PASS | 4 |
| Average keyword coverage | 100% |

### Final Workflow Evaluation

The final evaluation used the complete workflow, including validation tools and one possible revision.

| Metric | Result |
|---|---:|
| Total tests | 5 |
| Completed tests | 5 |
| Accepted answers | 5 |
| Workflow acceptance rate | 100% |
| Tests requiring revision | 3 |
| Average keyword coverage | 100% |
| Average response time | 4.03 seconds |

The final evaluation results are saved in `evaluation_full_results.json`.

### Interpretation

The final evaluation showed that all five answers passed the implemented checks after at most one revision.

Three tests required a revision.

However, the initial and final evaluations used different acceptance criteria. The results should not be interpreted as a directly comparable improvement in factual accuracy.

Keyword coverage and workflow acceptance are not the same as factual correctness.

For example, previous testing revealed incorrect explanations of Python `while` loops that were approved by the Verifier Agent.

In the final evaluation, the while-loop logic checker returned `NOT CHECKED`, so it did not independently verify the explanation.

More comprehensive tests and manual review would be necessary to measure factual accuracy reliably.

## 10. Docker Deployment

The application was successfully built and executed using Docker.

The Docker image uses Python 3.13.

Ollama remains on the host computer, while the Python application runs inside the container.

The container connects to Ollama using `host.docker.internal:11434` on the tested Docker Desktop environment.

A Docker named volume called `multi-agent-tutor-data` provides persistent storage.

### Docker Test Results

The following operations were tested successfully:

- Docker image build
- Connection to the three Ollama models
- Complete multi-agent question-answer workflow
- Tutor revision after failed validation
- Memory file creation
- Monitoring file creation
- Persistent volume storage between containers

The presence of `memory.json` and `monitoring.jsonl` was verified after the original application container exited.

Detailed Docker instructions are provided in `DOCKER.md`.

## 11. Problems and Solutions

### Problem 1: Wrong Topic

The Tutor sometimes answered an earlier topic instead of the current question.

**Solution:** I reduced unnecessary memory context and added topic-related checks.

### Problem 2: Internal Skill Text in Answers

The Tutor sometimes copied instructions from `SKILL.md`.

**Solution:** I updated the Tutor prompt and added a structural check.

### Problem 3: Incorrect Verification

The Verifier sometimes approved explanations containing factual errors.

**Solution:** I added Python validation tools and a revision mechanism.

These checks reduce some types of errors but do not guarantee correctness.

### Problem 4: Missing Python Examples

The Tutor sometimes generated explanations without code.

**Solution:** The quality checker rejects answers without a fenced Python code example.

### Problem 5: Docker Data Persistence

Container-generated memory and monitoring files were initially temporary.

**Solution:** I configured a persistent Docker volume and verified it using separate container runs.

## 12. Limitations

The current implementation has several limitations:

- Small language models can produce incorrect explanations.
- The Verifier Agent can make incorrect PASS or FAIL decisions.
- The topic checker relies partly on keyword matching.
- The logic checker supports only selected conditions.
- Python examples are syntax-checked, not automatically executed.
- Memory retrieval is simple and does not use embeddings.
- Model routing is static.
- Only five evaluation questions were used.
- Advanced tracing and alerting are not implemented.
- Ollama is hosted outside the Docker container.

## 13. Future Improvements

Possible improvements include:

- More evaluation questions and manually checked reference answers
- Automated unit tests for validation tools
- Safer execution tests for generated code
- Better memory retrieval
- Dynamic model selection
- More detailed tracing and alerting
- A web interface
- More reliable verification

## 14. Conclusion

In this project, I implemented a local multi-agent Python tutoring system using three different language models.

The Planner creates a plan, the Tutor generates an explanation, and the Verifier reviews the answer.

Additional Python tools detect selected errors and allow the Tutor to revise its response.

The system was tested locally and inside Docker. Monitoring, JSON memory, persistent Docker storage, and a five-question evaluation workflow were implemented.

The project demonstrates how multiple AI agents can cooperate on an educational task while also showing the limitations of automated LLM verification.