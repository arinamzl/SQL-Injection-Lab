import sqlite3
from pathlib import Path

# Database location
DB_PATH = Path(__file__).resolve().parent / "users.db"

# Connect to database
connection = sqlite3.connect(DB_PATH)

# Create cursor
cursor = connection.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

# Insert sample users
users = [
    ("admin", "admin123"),
    ("arina", "test456"),
    ("user1", "hello123")
]

cursor.executemany(
    "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
    users
)

# Save changes
connection.commit()

# Display users
cursor.execute("SELECT id, username FROM users")
results = cursor.fetchall()

print("Database created successfully!")
print("\nRegistered users:")

for user in results:
    print(user)

# Close connection
connection.close()

