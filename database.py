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


def vulnerable_login(uname, paswd):
    while True:

        query = (
            "SELECT * FROM users "
            "WHERE username = '" + uname + "' AND password = '" + paswd + "'"
        )
        print(query)
        c.execute(query)
        rows = c.fetchall()
        if rows:
            for row in rows:
                print("wellcome")
        else:
            print("Invalid username or password")


def safe_login(uname, paswd):
    while True:
        query = """
                SELECT * FROM users
                WHERE username = ? AND password = ?
                """
        print(query)
        c.execute(query, (uname, paswd))
        rows = c.fetchall()
        if rows:
            for row in rows:
                print("wellcome")
        else:
            print("Invalid username or password")


def main():
    login_type = input("[1]safe\n[2]vulnerable: ").strip()
    uname = input("username: ").strip()
    paswd = input("password: ").strip()
    if login_type == "1":
        safe_login(uname, paswd)
    elif login_type == "2":
        vulnerable_login(uname, paswd)
    else:
        print("Invalid option")


if __name__ == "__main__":
    main()
