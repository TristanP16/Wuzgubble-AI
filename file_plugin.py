from actions import (
    find_file,
    open_file
)

last_search_results = []


def handle_command(user_input):

    global last_search_results

    # Find Files

    if user_input.lower().startswith(
        "find "
    ):

        search_term = user_input[5:]

        results = find_file(
            search_term
        )

        last_search_results = results

        if not results:

            return "No files found."

        output = "Found:\n"

        for index, file in enumerate(
            results[:10],
            start=1
        ):

            output += (
                f"{index}. "
                f"{file}\n"
            )

        return output

    # Open Search Results

    if user_input.lower().startswith(
        "open result "
    ):

        try:

            result_number = int(
                user_input[12:]
            )

            filepath = (
                last_search_results[
                    result_number - 1
                ]
            )

            return open_file(
                filepath
            )

        except IndexError:

            return (
                "That result number does not exist."
            )

        except ValueError:

            return (
                "Please provide a valid result number."
            )

        except Exception as e:

            return (
                f"Error opening file: {e}"
            )

    return None