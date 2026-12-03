
import ast
import re
from pathlib import Path

from model_router import ask_agent
from memory import Memory
from tools import check_forbidden_names
from logic_checks import check_while_logic
from monitoring import workflow_trace


BASE_DIR = Path(__file__).resolve().parent
PROMPTS_DIR = BASE_DIR / "prompts"
SKILLS_DIR = BASE_DIR / "skills"
SOUL_FILE = BASE_DIR / "SOUL.md"


TOPICS = {
    "while loop": r"\bwhile\b",
    "for loop": r"\bfor\s+loops?\b",
    "variable": r"\bvariables?\b",
    "function": r"\bfunctions?\b",
    "list": r"\blists?\b",
    "tuple": r"\btuples?\b",
    "dictionary": r"\bdictionar(?:y|ies)\b"
}


def load_prompt(agent_name):
    path = PROMPTS_DIR / f"{agent_name}.txt"

    if not path.exists():
        raise FileNotFoundError(f"Prompt not found: {path}")

    return path.read_text(encoding="utf-8")


def load_skill(skill_name):
    path = SKILLS_DIR / skill_name / "SKILL.md"

    if not path.exists():
        raise FileNotFoundError(f"Skill not found: {path}")

    return path.read_text(encoding="utf-8")


def load_soul():
    if not SOUL_FILE.exists():
        raise FileNotFoundError(
            f"Agent identity file not found: {SOUL_FILE}"
        )

    return SOUL_FILE.read_text(encoding="utf-8")


def get_memory_context(question, memory):
    follow_up_words = (
        r"\b(it|that|previous|earlier|another|again|same)\b"
    )

    if not re.search(follow_up_words, question, re.I):
        return ""

    recent = memory.get_recent()

    if not recent:
        recent = memory.get_history()[-1:]

    if not recent:
        return ""

    last = recent[-1]

    return (
        "Previous conversation for context only:\n"
        f"Question: {last['question']}\n"
        f"Answer: {last['answer'][:350]}\n"
    )


def planner_agent(question, memory_context=""):
    prompt = load_prompt("planner")

    task = (
        f"{memory_context}\n"
        f"CURRENT QUESTION:\n{question}\n\n"
        "Plan only for the current question."
    )

    return ask_agent("planner", prompt, task)


def tutor_agent(question, plan, feedback="", memory_context=""):
    prompt = load_prompt("tutor")
    skill = load_skill("python_teaching")
    soul = load_soul()

    system_prompt = (
        f"{prompt}\n\n"
        f"AGENT IDENTITY AND CORE PRINCIPLES:\n{soul}\n\n"
        f"PRIVATE TEACHING GUIDANCE:\n{skill}\n\n"
        "Follow the agent identity and teaching guidance. "
        "Do not copy the SOUL or SKILL documents "
        "into your final answer. "
        "Answer the student's current question directly. "
        "Use simple English and correct Python examples."
    )

    task = (
        f"{memory_context}\n"
        f"CURRENT QUESTION:\n{question}\n\n"
        f"LEARNING PLAN:\n{plan}\n"
    )

    if feedback:
        task += (
            f"\nERRORS TO FIX:\n{feedback}\n"
            "Write a new, corrected tutorial answer. "
            "Do not copy internal documents.\n"
        )

    return ask_agent("tutor", system_prompt, task)


def verifier_agent(question, answer):
    prompt = load_prompt("verifier")

    prompt += (
        "\nCheck that the answer addresses the exact "
        "student question and contains a working "
        "Python example. Return FAIL if it does not."
    )

    task = (
        f"STUDENT QUESTION:\n{question}\n\n"
        f"TUTOR ANSWER:\n{answer}"
    )

    return ask_agent("verifier", prompt, task)


def get_decision(verification):
    lines = verification.strip().splitlines()

    if not lines:
        return "UNKNOWN"

    decision = lines[0].strip().upper()

    if decision in ("PASS", "FAIL"):
        return decision

    return "UNKNOWN"


def check_topic(question, answer):
    missing = []

    for topic, pattern in TOPICS.items():
        if re.search(pattern, question, re.I):
            answer_pattern = (
                r"\bfor\b" if topic == "for loop" else pattern
            )

            if not re.search(answer_pattern, answer, re.I):
                missing.append(topic)

    if missing:
        return False, "Missing topics: " + ", ".join(missing)

    return True, "Requested topics are mentioned."


def check_answer_quality(question, answer):
    problems = []

    leaked_headings = [
        "# Python Teaching Skill",
        "## Purpose",
        "## Instructions",
        "## Conversation Memory Rules",
        "## Important Python Rules",
        "# SOUL.md",
        "## 1. Identity",
        "## 11. Agent Philosophy"
    ]

    for heading in leaked_headings:
        if heading.lower() in answer.lower():
            problems.append(
                "Internal agent instructions were copied."
            )
            break

    code_blocks = re.findall(
        r"```(?:python|py)?[ \t]*\n(.*?)```",
        answer,
        re.DOTALL | re.IGNORECASE
    )

    if not code_blocks:
        problems.append("A Python code example is missing.")

    else:
        valid_trees = []

        for code in code_blocks:
            try:
                tree = ast.parse(code)
                valid_trees.append(tree)
            except SyntaxError:
                problems.append(
                    "A Python code example has invalid syntax."
                )

        if re.search(r"\bwhile\b", question, re.I):
            has_while = any(
                isinstance(node, ast.While)
                for tree in valid_trees
                for node in ast.walk(tree)
            )

            if not has_while:
                problems.append(
                    "The code example must contain a while loop."
                )

    if problems:
        return False, " ".join(problems)

    return True, "No structural problems detected."


def validate_answer(question, answer):
    print("\n--- Verifier Agent ---")
    verification = verifier_agent(question, answer)
    print(verification)

    names_ok, names_feedback = check_forbidden_names(
        question, answer
    )

    topic_ok, topic_feedback = check_topic(
        question, answer
    )

    quality_ok, quality_feedback = check_answer_quality(
        question, answer
    )

    logic_result, logic_feedback = check_while_logic(
        question, answer
    )

    logic_ok = logic_result is not False

    print("\n--- Python Validation Tool ---")
    print("Forbidden names check:", names_ok)
    print("Topic check:", topic_ok)
    print("Answer quality check:", quality_ok)

    if logic_result is None:
        print("While logic check: NOT CHECKED")
    else:
        print("While logic check:", logic_result)

    print("Names feedback:", names_feedback)
    print("Topic feedback:", topic_feedback)
    print("Quality feedback:", quality_feedback)
    print("Logic feedback:", logic_feedback)

    llm_ok = get_decision(verification) == "PASS"

    all_passed = (
        llm_ok
        and names_ok
        and topic_ok
        and quality_ok
        and logic_ok
    )

    feedback = (
        f"Verifier feedback: {verification}\n"
        f"Names feedback: {names_feedback}\n"
        f"Topic feedback: {topic_feedback}\n"
        f"Quality feedback: {quality_feedback}\n"
        f"Logic feedback: {logic_feedback}"
    )

    return all_passed, feedback


def run_question_workflow(question, memory):
    memory_context = get_memory_context(question, memory)

    print("\n--- Planner Agent ---")
    plan = planner_agent(question, memory_context)
    print(plan)

    print("\n--- Tutor Agent ---")
    answer = tutor_agent(
        question,
        plan,
        memory_context=memory_context
    )
    print(answer)

    passed, feedback = validate_answer(question, answer)

    if not passed:
        print("\n--- Tutor Revision ---")

        answer = tutor_agent(
            question,
            plan,
            feedback=feedback,
            memory_context=memory_context
        )
        print(answer)

        print("\n--- Second Verification ---")
        passed, feedback = validate_answer(question, answer)

    print("\n--- Final Answer ---")

    if passed:
        print(answer)
        memory.add(question, answer)
        print("\nAnswer saved to memory.")

    else:
        print("The answer could not be verified.")
        print("Please review the draft carefully:")
        print(answer)
        print("\nUnverified answer was not saved.")


def answer_question(question, memory):
    with workflow_trace() as trace_id:
        print("\n--- Workflow Trace ---")
        print("Trace ID:", trace_id)

        run_question_workflow(question, memory)


def main():
    memory = Memory()

    print("Welcome to the Multi-Agent Python Tutor!")
    print("Type 'exit' to stop.")

    while True:
        question = input("\nAsk a Python question: ").strip()

        if question.lower() == "exit":
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        answer_question(question, memory)


if __name__ == "__main__":
    main()
