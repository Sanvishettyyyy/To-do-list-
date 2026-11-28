import sqlite3

connection = sqlite3.connect("tasks.db")
cursor = connection.cursor()

cursor.execute("""
ALTER TABLE tasks
ADD COLUMN completed INTEGER DEFAULT 0
""")

connection.commit()
connection.close()

print("Completed column added successfully!")