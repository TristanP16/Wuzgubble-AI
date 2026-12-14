import sqlite3

DB_PATH = "database/tasks.db"


def initialize_tasks():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT,
        completed INTEGER DEFAULT 0
    )
    """)

    conn.commit()
    conn.close()


def add_task(task_name):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tasks
        (task)
        VALUES (?)
        """,
        (task_name,)
    )

    conn.commit()
    conn.close()

    return "Task added."


def get_tasks():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, task
    FROM tasks
    WHERE completed = 0
    """)

    tasks = cursor.fetchall()

    conn.close()

    return tasks


def complete_task(task_id):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE tasks
        SET completed = 1
        WHERE id = ?
        """,
        (task_id,)
    )

    conn.commit()
    conn.close()

    return "Task completed."


def get_completed_tasks():

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, task
    FROM tasks
    WHERE completed = 1
    """)

    tasks = cursor.fetchall()

    conn.close()

    return tasks


def delete_task(task_id):

    conn = sqlite3.connect(DB_PATH)

    cursor = conn.cursor()

    cursor.execute(
        """
        DELETE FROM tasks
        WHERE id = ?
        """,
        (task_id,)
    )

    conn.commit()
    conn.close()

    return "Task deleted."