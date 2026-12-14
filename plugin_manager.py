from plugins.task_plugin import (
    handle_command as task_plugin
)

from plugins.file_plugin import (
    handle_command as file_plugin
)

from plugins.system_plugin import (
    handle_command as system_plugin
)

from plugins.web_plugin import (
    handle_command as web_plugin
)

from plugins.memory_plugin import (
    handle_command as memory_plugin
)

from plugins.app_plugin import (
    handle_command as app_plugin
)


plugins = [
    task_plugin,
    file_plugin,
    system_plugin,
    web_plugin,
    memory_plugin,
    app_plugin
]


def run_plugins(user_input):

    for plugin in plugins:

        result = plugin(user_input)

        if result:

            return result

    return None