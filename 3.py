import sqlite3
conn = sqlite3.connect(r"C:/Users/User1/Desktop/бд/123.db")
cursor = conn.cursor()
cursor.execute("SELECT * FROM users")
for row in cursor.fetchall():
 print(row)
conn.close()









