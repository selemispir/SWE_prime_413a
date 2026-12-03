
import json
import re
import time
from pathlib import Path

from main import planner_agent, tutor_agent, validate_answer
from logic_checks import check_while_logic


BASE_DIR = Path(__file__).resolve().parent

TEST_FILE = BASE_DIR / "evaluation_cases.json"
RESULT_FILE = BASE_DIR / "evaluation_full_results.json"


def keyword_coverage(answer, keywords):
    if not keywords:
        return 100.0

    found = 0

    for keyword in keywords:
        pattern = rf"\b{re.escape(keyword)}\b"

        if re.search(pattern, answer, re.IGNORECASE):
            found += 1

    return round(found / len(keywords) * 100, 2)


def evaluate():
    with open(TEST_FILE, "r", encoding="utf-8") as file:
        cases = json.load(file)

    results = []

    print("\n=== Full Multi-Agent Evaluation ===")

    for case in cases:
        question = case["question"]
        keywords = case["expected_keywords"]

        print(f"\nTest {case['id']}: {question}")

        start = time.perf_counter()

        result = {
            "test_id": case["id"],
            "question": question,
            "completed": False,
            "accepted": False,
            "revised": False
        }

        try:
            plan = planner_agent(question)
            answer = tutor_agent(question, plan)

            passed, feedback = validate_answer(
                question, answer
            )

            first_attempt_passed = passed
            revised = False

            if not passed:
                revised = True

                answer = tutor_agent(
                    question,
                    plan,
                    feedback=feedback
                )

                passed, feedback = validate_answer(
                    question, answer
                )

            coverage = keyword_coverage(
                answer, keywords
            )

            logic_result, logic_feedback = check_while_logic(
                question, answer
            )

            result.update({
                "completed": True,
                "accepted": passed,
                "first_attempt_passed": first_attempt_passed,
                "revised": revised,
                "keyword_coverage": coverage,
                "while_logic_result": logic_result,
                "while_logic_feedback": logic_feedback,
                "final_answer": answer,
                "last_feedback": feedback
            })

            print("Accepted:", passed)
            print("Revision used:", revised)
            print("Keyword coverage:", coverage)

        except Exception as error:
            result["error"] = str(error)
            print("Error:", error)

        result["duration_seconds"] = round(
            time.perf_counter() - start, 2
        )

        print("Time:", result["duration_seconds"], "seconds")

        results.append(result)

    with open(RESULT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    completed = [
        item for item in results if item["completed"]
    ]

    accepted = sum(
        item["accepted"] for item in completed
    )

    revisions = sum(
        item["revised"] for item in completed
    )

    average_coverage = (
        sum(
            item["keyword_coverage"]
            for item in completed
        ) / len(completed)
        if completed else 0
    )

    average_time = (
        sum(
            item["duration_seconds"]
            for item in completed
        ) / len(completed)
        if completed else 0
    )

    acceptance_rate = (
        accepted / len(completed) * 100
        if completed else 0
    )

    print("\n=== Final Evaluation Summary ===")
    print("Total tests:", len(results))
    print("Completed tests:", len(completed))
    print("Accepted answers:", accepted)
    print("Acceptance rate:", round(acceptance_rate, 2), "%")
    print("Revisions used:", revisions)
    print(
        "Average keyword coverage:",
        round(average_coverage, 2), "%"
    )
    print(
        "Average time:",
        round(average_time, 2), "seconds"
    )
    print("Results saved to evaluation_full_results.json")


if __name__ == "__main__":
    evaluate()
