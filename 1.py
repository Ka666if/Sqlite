import sqlite3
conn = sqlite3.connect(r'C:/Users/User1/Desktop/бд/123.db')
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER
)
''')
conn.commit()
cursor.execute("SELECT COUNT(*) FROM users")
count = cursor.fetchone()[0]
if count == 0:
    cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Анна", 25))
    cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Борис", 32))
    cursor.execute("INSERT INTO users (name, age) VALUES (?, ?)", ("Вика", 20))
    conn.commit()
cursor.execute("SELECT * FROM users")
rows = cursor.fetchall()
for row in rows:
    print(row)
conn.close()