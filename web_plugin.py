from actions import (
    open_website,
    search_web
)


def handle_command(user_input):

    # Website Launcher

    if user_input.lower().startswith(
        "website "
    ):

        site = user_input.lower().replace(
            "website ",
            ""
        )

        return open_website(site)

    # Web Search

    if user_input.lower().startswith(
        "search "
    ):

        query = user_input[7:]

        return search_web(query)

    return None