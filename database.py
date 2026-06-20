import sqlite3

conn = sqlite3.connect("health.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    name TEXT,

    email TEXT UNIQUE,

    password TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS reports(

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    username TEXT,

    report_name TEXT,

    health_score INTEGER,

    risk_level TEXT
)
""")

conn.commit()

conn.close()

print("Database Created Successfully")