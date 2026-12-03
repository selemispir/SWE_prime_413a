
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import Mock, patch

import main


class TestMultiAgentWorkflow(unittest.TestCase):

    def setUp(self):
        # Fake memory prevents changes to real memory.json.
        self.memory = Mock()
        self.memory.get_recent.return_value = []
        self.memory.get_history.return_value = []

    def test_correct_answer(self):
        question = "What is a variable in Python?"

        answer = """A Python variable refers to a value.

```python
x = 10
print(x)
```
"""

        with patch.object(
            main, "planner_agent", return_value="Explain variables"
        ), patch.object(
            main, "tutor_agent", return_value=answer
        ) as tutor, patch.object(
            main, "verifier_agent", return_value="PASS"
        ) as verifier:

            with redirect_stdout(io.StringIO()):
                main.answer_question(question, self.memory)

        self.assertEqual(tutor.call_count, 1)
        self.assertEqual(verifier.call_count, 1)
        self.memory.add.assert_called_once_with(
            question, answer
        )

    def test_revision_after_missing_code(self):
        question = "What is a for loop in Python?"

        first_answer = "A for loop repeats over items."

        revised_answer = """A for loop iterates over items.

```python
for i in range(3):
    print(i)
```
"""

        with patch.object(
            main, "planner_agent", return_value="Explain for loops"
        ), patch.object(
            main, "tutor_agent",
            side_effect=[first_answer, revised_answer]
        ) as tutor, patch.object(
            main, "verifier_agent", return_value="PASS"
        ) as verifier:

            with redirect_stdout(io.StringIO()):
                main.answer_question(question, self.memory)

        # The Python tool should reject the first answer.
        self.assertEqual(tutor.call_count, 2)
        self.assertEqual(verifier.call_count, 2)

        self.memory.add.assert_called_once_with(
            question, revised_answer
        )

        feedback = tutor.call_args_list[1].kwargs["feedback"]
        self.assertIn(
            "A Python code example is missing",
            feedback
        )

    def test_failed_answer_not_saved(self):
        question = "What is a while loop in Python?"

        answer = """A while loop repeats while a condition is True.

```python
count = 0
while count < 3:
    print(count)
    count += 1
```
"""

        with patch.object(
            main, "planner_agent", return_value="Explain while loops"
        ), patch.object(
            main, "tutor_agent",
            side_effect=[answer, answer]
        ) as tutor, patch.object(
            main, "verifier_agent", return_value="FAIL"
        ) as verifier:

            with redirect_stdout(io.StringIO()):
                main.answer_question(question, self.memory)

        self.assertEqual(tutor.call_count, 2)
        self.assertEqual(verifier.call_count, 2)

        # Unverified answers must not be stored.
        self.memory.add.assert_not_called()

    def test_exit_command(self):
        # Test that the interactive application stops on exit.
        with patch.object(
            main, "Memory", return_value=self.memory
        ), patch(
            "builtins.input",
            side_effect=["What is a list?", "exit"]
        ), patch.object(
            main, "answer_question"
        ) as answer_function:

            with redirect_stdout(io.StringIO()):
                main.main()

        answer_function.assert_called_once_with(
            "What is a list?",
            self.memory
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
