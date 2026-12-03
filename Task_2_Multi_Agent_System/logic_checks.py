
import re
import operator


OPERATORS = {
    "<": operator.lt,
    ">": operator.gt,
    "<=": operator.le,
    ">=": operator.ge,
    "==": operator.eq,
    "!=": operator.ne
}


def check_while_logic(question, answer):
    if "while" not in question.lower():
        return None, "Not a while-loop question."

    condition = re.search(
        r"^\s*while\s+(\w+)\s*(<=|>=|==|!=|<|>)\s*(-?\d+)\s*:",
        answer,
        re.MULTILINE
    )

    if not condition:
        return None, "No supported numeric while condition found."

    variable = condition.group(1)
    symbol = condition.group(2)
    limit = int(condition.group(3))

    pattern = (
        rf"\b(?:when|since|if)\s+`?{re.escape(variable)}`?"
        rf"\s+is\s+(?:now\s+)?(-?\d+)"
        rf"\b[^\n]{{0,100}}?\bthe\s+condition\s+is\s+"
        rf"(true|false)"
    )

    claims = re.findall(pattern, answer, re.IGNORECASE)

    if not claims:
        return None, "No supported condition claims found."

    for value_text, claimed_text in claims:
        value = int(value_text)
        actual = OPERATORS[symbol](value, limit)
        claimed = claimed_text.lower() == "true"

        if actual != claimed:
            return False, (
                f"Incorrect explanation: {variable} = {value}. "
                f"The condition {variable} {symbol} {limit} "
                f"is {actual}, not {claimed}."
            )

    return True, "Checked condition claims are correct."


if __name__ == "__main__":
    question = "Explain a while loop in Python."

    wrong_answer = """
```python
count = 0
while count < 5:
    print(count)
    count += 1
```
Since `count` is now 4, the condition is false.
"""

    correct_answer = """
```python
count = 0
while count < 5:
    print(count)
    count += 1
```
Since `count` is now 4, the condition is true.
When `count` is 5, the condition is false.
"""

    result1, feedback1 = check_while_logic(
        question, wrong_answer
    )

    result2, feedback2 = check_while_logic(
        question, correct_answer
    )

    print("Wrong answer test:", result1)
    print("Feedback:", feedback1)

    print("\nCorrect answer test:", result2)
    print("Feedback:", feedback2)

    assert result1 is False
    assert result2 is True

    print("\nLogic tests passed!")
