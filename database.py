import sqlite3

conn = sqlite3.connect("student.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS student(
    name TEXT,
    mark INTEGER
)
""")

cursor.execute("INSERT INTO student VALUES('Dinesh', 90)")

conn.commit()

cursor.execute("SELECT * FROM student")

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()