from actions import (
    open_app
)


def handle_command(user_input):

    if user_input.lower().startswith(
        "open "
    ):

        app_name = user_input.lower().replace(
            "open ",
            ""
        )

        return open_app(
            app_name
        )

    return None