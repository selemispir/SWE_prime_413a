
from unittest.mock import patch
import main

# Simulate a failed verification
with patch("builtins.input", return_value="What is a list?"):
    with patch.object(main, "planner_agent", return_value="Explain with an example"):
        with patch.object(main, "tutor_agent", side_effect=[
            "This is the first answer.",
            "A Python list stores items and uses square brackets, like [1, 2, 3]."
        ]) as tutor:
            with patch.object(main, "verifier_agent", side_effect=[
                "FAIL\nThe first answer is incomplete.",
                "PASS\nThe revised answer is clear."
            ]) as verifier:

                main.main()

                assert tutor.call_count == 2
                assert verifier.call_count == 2

print("\nWorkflow test passed!")
