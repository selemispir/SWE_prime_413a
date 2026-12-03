
import re


def check_forbidden_names(question, answer):
    match = re.search(
        r"without using\s+(.+?)(?:[?.!]|$)",
        question,
        re.IGNORECASE
    )

    if not match:
        return True, "No forbidden names found in the question."

    text = match.group(1).replace(" or ", ",")
    text = text.replace(" and ", ",")

    forbidden_names = [
        name.strip().strip("`'\" ")
        for name in text.split(",")
        if name.strip()
    ]

    used_names = []

    for name in forbidden_names:
        pattern = rf"\b{re.escape(name)}\b"

        if re.search(pattern, answer, re.IGNORECASE):
            used_names.append(name)

    if used_names:
        return False, (
            "The answer contains forbidden names: "
            + ", ".join(used_names)
        )

    return True, "The answer avoids the forbidden names."


if __name__ == "__main__":
    question = (
        "Give another example without using age, name, or score."
    )

    answer = """
    name = "John"
    fruit = "apple"
    print(name)
    """

    passed, feedback = check_forbidden_names(
        question, answer
    )

    print("Passed:", passed)
    print("Feedback:", feedback)
