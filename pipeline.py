import sqlite3

logs = [
    ("INFO", "System started"),
    ("ERROR", "Something failed")
]

conn = sqlite3.connect('logs.db')
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS logs(level TEXT, message TEXT)")

cur.executemany("INSERT INTO logs VALUES (?,?)", logs)
conn.commit()
conn.close()
