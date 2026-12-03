
from ollama import chat
from monitoring import monitor_agent


MODEL_CONFIG = {
    "planner": "qwen3:1.7b",
    "tutor": "llama3.2:1b",
    "verifier": "gemma3:1b"
}


def get_model(agent_name):
    if agent_name not in MODEL_CONFIG:
        raise ValueError(f"Unknown agent: {agent_name}")

    return MODEL_CONFIG[agent_name]


def ask_agent(agent_name, system_prompt, question):
    model = get_model(agent_name)

    def call_model():
        response = chat(
            model=model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ],
            options={"temperature": 0},
            think=False
        )

        return response.message.content

    return monitor_agent(
        agent_name,
        model,
        call_model
    )
