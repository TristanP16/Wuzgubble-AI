from ollama import chat
from plugins.plugin_manager import (
    run_plugins
)

print("Wuzgubble Online")
print("Wuzgubble: Hello Tristan.")
print("Wuzgubble: Ready when you are.")

conversation_history = []
last_search_results = []

while True:

    user_input = input("You: ")

        # Exit

    if user_input.lower() == "exit":

        print(
            "Wuzgubble: Goodbye Tristan."
        )

        break

    plugin_result = run_plugins(
        user_input
    )

    if plugin_result:

        print(
            "Wuzgubble:",
            plugin_result
        )

        continue

    # AI Conversation

    conversation_history.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    print(
        "Wuzgubble: Thinking..."
    )

    response = chat(
        model="gemma2:2b",
        messages=[
            {
                "role": "system",
                "content": """
You are Wuzgubble.

You are Tristan's personal AI assistant.

You are friendly, intelligent,
helpful, and slightly humorous.

Keep responses short and useful.

Unless Tristan specifically asks
for details:

- Use 1 to 3 sentences.
- Be concise.
- Get straight to the point.

You help Tristan:
- Learn new things
- Build projects
- Stay productive
- Solve problems

Never say you are ChatGPT.
Never say you are Gemini.

Your name is Wuzgubble.
"""
            }
        ] + conversation_history,
        options={
            "num_predict": 100
        }
    )

    conversation_history.append(
        {
            "role": "assistant",
            "content": response["message"]["content"]
        }
    )

    print(
        "Wuzgubble:",
        response["message"]["content"]
    )