import sqlite3

conn = sqlite3.connect("database/memories.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS memories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT,
    key TEXT,
    value TEXT
)
""")

conn.commit()

print("Memory Table Created")

conn.close()