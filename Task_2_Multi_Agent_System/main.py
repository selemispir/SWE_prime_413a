
from pathlib import Path

from model_router import ask_agent
from memory import Memory
from tools import check_forbidden_names


BASE_DIR = Path(__file__).resolve().parent
PROMPTS_DIR = BASE_DIR / "prompts"
SKILLS_DIR = BASE_DIR / "skills"


def load_prompt(agent_name):
    file_path = PROMPTS_DIR / f"{agent_name}.txt"

    if not file_path.exists():
        raise FileNotFoundError(
            f"Prompt file not found: {file_path}"
        )

    return file_path.read_text(encoding="utf-8")


def load_skill(skill_name):
    file_path = SKILLS_DIR / skill_name / "SKILL.md"

    if not file_path.exists():
        raise FileNotFoundError(
            f"Skill file not found: {file_path}"
        )

    return file_path.read_text(encoding="utf-8")


def get_memory_context(memory):
    recent = memory.get_recent()

    if not recent:
        recent = memory.get_history()[-3:]

    if not recent:
        return "No previous conversations."

    context = "Previous student conversations:\n"

    for item in recent[-3:]:
        context += (
            f"Question: {item['question']}\n"
            f"Answer: {item['answer'][:500]}\n\n"
        )

    return context


def planner_agent(question, memory_context=""):
    prompt = load_prompt("planner")

    task = (
        f"Previous learning context:\n{memory_context}\n\n"
        f"Current student question:\n{question}\n\n"
        "Focus on the current question. "
        "Treat previous conversations as reference data."
    )

    return ask_agent("planner", prompt, task)


def tutor_agent(question, plan, feedback="", memory_context=""):
    prompt = load_prompt("tutor")
    skill = load_skill("python_teaching")

    system_prompt = (
        f"{prompt}\n\n"
        f"ADDITIONAL TEACHING SKILL:\n{skill}"
    )

    task = (
        f"Previous learning context:\n{memory_context}\n\n"
        f"Current student question:\n{question}\n\n"
        f"Learning plan:\n{plan}\n"
    )

    if feedback:
        task += (
            f"\nProblems to correct:\n{feedback}\n"
            "Fix these problems in your new answer.\n"
        )

    return ask_agent("tutor", system_prompt, task)


def verifier_agent(question, answer):
    prompt = load_prompt("verifier")

    task = (
        f"Student question:\n{question}\n\n"
        f"Tutor answer:\n{answer}"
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


def validate_answer(question, answer):
    print("\n--- Verifier Agent ---")
    verification = verifier_agent(question, answer)
    print(verification)

    print("\n--- Python Validation Tool ---")
    tool_passed, tool_feedback = check_forbidden_names(
        question, answer
    )

    print("Passed:", tool_passed)
    print("Feedback:", tool_feedback)

    llm_passed = get_decision(verification) == "PASS"

    all_passed = llm_passed and tool_passed

    feedback = (
        f"Verifier feedback:\n{verification}\n\n"
        f"Python tool feedback:\n{tool_feedback}"
    )

    return all_passed, feedback


def answer_question(question, memory):
    memory_context = get_memory_context(memory)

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
        print("Please review the following draft carefully:")
        print(answer)
        print("\nUnverified answer was not saved.")


def main():
    memory = Memory()

    print("Welcome to the Multi-Agent Python Tutor!")
    print("Type 'exit' to stop the program.")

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
