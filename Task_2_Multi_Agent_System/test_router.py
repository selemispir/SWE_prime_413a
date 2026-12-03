
from model_router import get_model


print("Planner:", get_model("planner"))
print("Tutor:", get_model("tutor"))
print("Verifier:", get_model("verifier"))

assert get_model("planner") == "qwen3:1.7b"
assert get_model("tutor") == "llama3.2:1b"
assert get_model("verifier") == "gemma3:1b"

print("\nRouter test passed!")
