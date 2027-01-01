import sqlite3


def authenticate(username: str, password: str):
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (id INT, username TEXT, password_hash TEXT, role TEXT)")
    # Exemplo intencionalmente vulnerável para laboratório local (SQL Injection)
    query = f"SELECT id, role FROM users WHERE username = '{username}' AND password_hash = '{password}'"
    return cur.execute(query).fetchall()
