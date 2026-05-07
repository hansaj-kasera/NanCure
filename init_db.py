import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

# USERS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
)
""")

# LOGS TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    food TEXT,
    quantity TEXT,
    date TEXT
)
""")

conn.commit()
conn.close()

print("Database ready ✅")