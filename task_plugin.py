from tasks import (
    add_task,
    get_tasks,
    complete_task,
    get_completed_tasks,
    delete_task
)


def handle_command(user_input):

    if user_input.lower().startswith(
        "add task "
    ):

        task_name = user_input[9:]

        return add_task(task_name)

    if user_input.lower() == "show tasks":

        tasks = get_tasks()

        if not tasks:
            return "No active tasks."

        output = "Current Tasks:\n"

        for task in tasks:

            output += (
                f"{task[0]}. "
                f"{task[1]}\n"
            )

        return output

    if user_input.lower() == "show completed tasks":

        tasks = get_completed_tasks()

        if not tasks:
            return "No completed tasks."

        output = "Completed Tasks:\n"

        for task in tasks:

            output += (
                f"{task[0]}. "
                f"{task[1]}\n"
            )

        return output

    if user_input.lower().startswith(
        "complete task "
    ):

        try:

            task_id = int(
                user_input[14:]
            )

            return complete_task(task_id)

        except ValueError:

            return "Invalid task ID."

    if user_input.lower().startswith(
        "delete task "
    ):

        try:

            task_id = int(
                user_input[12:]
            )

            return delete_task(task_id)

        except ValueError:

            return "Invalid task ID."

    return None
