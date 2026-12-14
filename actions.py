import os
import subprocess
import webbrowser


def open_notepad():

    subprocess.Popen("notepad.exe")

    return "Opening Notepad..."


def open_calculator():

    subprocess.Popen("calc.exe")

    return "Opening Calculator..."


def open_app(app_name):

    apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe"
    }

    if app_name == "edge":

        webbrowser.open(
            "https://www.bing.com"
        )

        return "Opening Edge..."

    if app_name in apps:

        subprocess.Popen(
            apps[app_name]
        )

        return (
            f"Opening "
            f"{app_name.title()}..."
        )

    return (
        f"I don't know "
        f"how to open "
        f"{app_name} yet."
    )


def open_website(site):

    websites = {
        "youtube": "https://youtube.com",
        "github": "https://github.com",
        "gmail": "https://mail.google.com",
        "espn": "https://espn.com",
        "bing": "https://bing.com"
    }

    if site in websites:

        webbrowser.open(
            websites[site]
        )

        return (
            f"Opening "
            f"{site.title()}..."
        )

    return (
        "I don't know "
        "that website yet."
    )


def search_web(query):

    search_url = (
        "https://www.bing.com/search?q="
        + query.replace(" ", "+")
    )

    webbrowser.open(search_url)

    return (
        f"Searching for "
        f"'{query}'..."
    )


def find_file(search_term):

    matches = []

    ignored_dirs = {
        "$Recycle.Bin",
        "System Volume Information",
        "Windows",
        "Program Files",
        "Program Files (x86)"
    }

    for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":

        drive = f"{letter}:\\"

        if not os.path.exists(drive):
            continue

        for root, dirs, files in os.walk(
            drive,
            topdown=True
        ):

            dirs[:] = [
                d for d in dirs
                if d not in ignored_dirs
            ]

            try:

                for file in files:

                    if (
                        search_term.lower()
                        in file.lower()
                    ):

                        matches.append(
                            os.path.join(
                                root,
                                file
                            )
                        )

            except Exception:

                continue

    return matches

def open_file(filepath):

    try:

        os.startfile(filepath)

        return "Opening file..."

    except Exception as e:

        return f"Error: {e}"