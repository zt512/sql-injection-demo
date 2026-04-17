import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    username TEXT,
    password TEXT
)
""")

# Add a test user
cursor.execute("INSERT INTO users VALUES ('admin', 'password123')")
conn.commit()