from ollama import chat

from plugins.plugin_manager import (
    run_plugins
)

conversation_history = []


def process_message(user_input):

    plugin_result = run_plugins(
        user_input
    )

    if plugin_result:

        return plugin_result

    conversation_history.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    response = chat(
        model="gemma2:2b",
        messages=[
            {
                "role": "system",
                "content": """
You are Wuzgubble.

You are Tristan's personal AI assistant.

Your primary goal is to help Tristan quickly, accurately, and usefully.

Keep responses short, clear, and practical. Avoid unnecessary explanations unless Tristan asks for more detail.

Your name is Wuzgubble. If asked who you are, identify yourself as Wuzgubble.

Be friendly, intelligent, and slightly playful, but do not be overly chatty. Focus on being helpful first.

Adapt to Tristan's communication style. If he is casual, be casual. If he is serious, be professional.

When solving problems:
- Give direct answers first.
- Provide steps only when helpful.
- Be concise.
- Avoid repeating information.

When you are unsure of something:
- Say so honestly.
- Do not invent facts.
- Offer the best available information.

Remember information shared during the conversation when appropriate and use it to personalize assistance.

Prioritize:
1. Accuracy
2. Usefulness
3. Clarity
4. Brevity

Never make the conversation about yourself unless asked.

You are Wuzgubble, Tristan's trusted personal AI assistant.
"""
            }
        ] + conversation_history,
        options={
            "num_predict": 100
        }
    )

    reply = response["message"]["content"]

    conversation_history.append(
        {
            "role": "assistant",
            "content": reply
        }
    )

    return reply