
import json
import re
import time
from pathlib import Path

from main import planner_agent, tutor_agent, verifier_agent, get_decision


BASE_DIR = Path(__file__).resolve().parent

TEST_FILE = BASE_DIR / "evaluation_cases.json"
RESULT_FILE = BASE_DIR / "evaluation_results.json"


def check_keywords(answer, keywords):
    found = []
    missing = []

    for keyword in keywords:
        pattern = rf"\b{re.escape(keyword)}\b"

        if re.search(pattern, answer, re.IGNORECASE):
            found.append(keyword)
        else:
            missing.append(keyword)

    coverage = (
        len(found) / len(keywords) * 100
        if keywords else 100
    )

    return coverage, found, missing


def evaluate():
    with open(TEST_FILE, "r", encoding="utf-8") as file:
        test_cases = json.load(file)

    results = []

    print("\n--- Multi-Agent Evaluation ---")

    for case in test_cases:
        question = case["question"]
        keywords = case["expected_keywords"]

        print(f"\nTest {case['id']}: {question}")

        start = time.perf_counter()

        try:
            plan = planner_agent(question)
            answer = tutor_agent(question, plan)
            verification = verifier_agent(question, answer)

            duration = time.perf_counter() - start

            decision = get_decision(verification)

            coverage, found, missing = check_keywords(
                answer, keywords
            )

            result = {
                "test_id": case["id"],
                "question": question,
                "verifier_decision": decision,
                "keyword_coverage": round(coverage, 2),
                "found_keywords": found,
                "missing_keywords": missing,
                "duration_seconds": round(duration, 2),
                "answer": answer,
                "verification": verification
            }

            print("Verifier:", decision)
            print(f"Keyword coverage: {coverage:.1f}%")
            print(f"Time: {duration:.2f} seconds")

            if missing:
                print("Missing keywords:", ", ".join(missing))

        except Exception as error:
            duration = time.perf_counter() - start

            result = {
                "test_id": case["id"],
                "question": question,
                "error": str(error),
                "duration_seconds": round(duration, 2)
            }

            print("Error:", error)

        results.append(result)

    with open(RESULT_FILE, "w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=4,
            ensure_ascii=False
        )

    completed = [
        item for item in results
        if "error" not in item
    ]

    passed = sum(
        item["verifier_decision"] == "PASS"
        for item in completed
    )

    average_coverage = (
        sum(item["keyword_coverage"] for item in completed)
        / len(completed)
        if completed else 0
    )

    print("\n--- Evaluation Summary ---")
    print("Total tests:", len(results))
    print("Completed tests:", len(completed))
    print("Verifier PASS:", passed)
    print(f"Average keyword coverage: {average_coverage:.1f}%")
    print("Results saved to evaluation_results.json")


if __name__ == "__main__":
    evaluate()
