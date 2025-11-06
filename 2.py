import sqlite3
conn = sqlite3.connect('C:/Users/User1/Desktop/бд/123.db')
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print(cursor.fetchall())
conn.close()