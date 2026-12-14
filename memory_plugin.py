from memory import (
    save_memory,
    get_memory
)


def handle_command(user_input):

    # Save Memory

    if user_input.startswith(
        "remember "
    ):

        memory_data = user_input.replace(
            "remember ",
            ""
        )

        if "=" in memory_data:

            key, value = memory_data.split(
                "=",
                1
            )

            key = key.strip()
            value = value.strip()

            save_memory(
                "user_memory",
                key,
                value
            )

            return (
                f"I'll remember that "
                f"{key} is {value}."
            )

        return (
            "Please use "
            "remember key = value"
        )

    # Recall Memory

    memory = get_memory(
        user_input
    )

    if memory:

        return memory

    return None