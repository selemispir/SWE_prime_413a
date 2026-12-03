
import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
MEMORY_FILE = BASE_DIR / "memory.json"


class Memory:
    def __init__(self):
        self.short_term = []
        self.long_term = self.load_memory()

    def load_memory(self):
        if MEMORY_FILE.exists():
            with open(MEMORY_FILE, "r", encoding="utf-8") as file:
                return json.load(file)

        return []

    def add(self, question, answer):
        interaction = {
            "question": question,
            "answer": answer
        }

        self.short_term.append(interaction)
        self.short_term = self.short_term[-5:]

        self.long_term.append(interaction)
        self.save_memory()

    def save_memory(self):
        with open(MEMORY_FILE, "w", encoding="utf-8") as file:
            json.dump(
                self.long_term,
                file,
                indent=4,
                ensure_ascii=False
            )

    def get_recent(self):
        return self.short_term

    def get_history(self):
        return self.long_term


if __name__ == "__main__":
    memory = Memory()

    memory.add(
        "What is a variable?",
        "A variable stores a value."
    )

    print("Short-term memory:", memory.get_recent())
    print("Long-term memory:", memory.get_history())
