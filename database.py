import sqlite3
from pathlib import Path

database_path = Path(__file__).parent / "database.db"
conn = sqlite3.connect(database_path)
c = conn.cursor()
users = {"mehdi": "6uPtP", "inky": "fBBvC9u4", "nim": "Al3o"}

c.execute("""
          CREATE TABLE IF NOT EXISTS users (
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          username TEXT UNIQUE NOT NULL,
          password TEXT NOT NULL
          )
""")
conn.commit()

for user in users.items():
    c.execute(
        """
          INSERT OR IGNORE INTO users (username, password)
          VALUES (?,?)
          """,
        (user[0], user[1]),
    )
conn.commit()
