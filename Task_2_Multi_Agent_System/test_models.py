
import time
from ollama import chat

models = [
    "qwen3:1.7b",
    "llama3.2:1b",
    "gemma3:1b"
]

question = "Explain Python loops in two simple sentences."

for model in models:
    print("\n--------------------------")
    print("Model:", model)

    start = time.time()

    try:
        response = chat(
            model=model,
            messages=[
                {"role": "user", "content": question}
            ],
            options={"temperature": 0},
            think=False
        )

        elapsed = time.time() - start

        print("Answer:", response.message.content)
        print("Response time:", round(elapsed, 2), "seconds")

    except Exception as error:
        print("Error:", error)
