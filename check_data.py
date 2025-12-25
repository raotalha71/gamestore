import sqlite3

# Connect to the database
conn = sqlite3.connect('game.db')
cursor = conn.cursor()

# Check admin table
cursor.execute("SELECT * FROM tblAdmin")
admins = cursor.fetchall()
print(f"Admins in database: {len(admins)}")
for admin in admins:
    print(f"  ID: {admin[0]}, Name: {admin[2]}")

# Check user table
cursor.execute("SELECT * FROM tblUser")
users = cursor.fetchall()
print(f"\nUsers in database: {len(users)}")
for user in users:
    print(f"  ID: {user[0]}, Name: {user[1]}")

conn.close()