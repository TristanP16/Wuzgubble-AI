import sqlite3

conn = sqlite3.connect("database/memories.db")

cursor = conn.cursor()

cursor.execute("""
INSERT INTO memories
(category, key, value)
VALUES (?, ?, ?)
""", (
    "games",
    "favorite_game",
    "Madden 26"
))

conn.commit()

print("Memory Saved")

conn.close()