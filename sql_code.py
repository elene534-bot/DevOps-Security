import sqlite3


def find_user_unsafe(username: str):
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (id INTEGER, username TEXT)")
    cur.execute("INSERT INTO users VALUES (1, 'demo_user')")
    query = f"SELECT id, username FROM users WHERE username = '{username}'"
    return cur.execute(query).fetchall()