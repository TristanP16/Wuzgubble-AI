import sqlite3

conn = sqlite3.connect("database/memories.db")

cursor = conn.cursor()

cursor.execute("""
SELECT value
FROM memories
WHERE key = ?
""", ("favorite_game",))

result = cursor.fetchone()

if result:
    print(f"Tristan's favorite game is {result[0]}")
else:
    print("Memory not found.")

conn.close()