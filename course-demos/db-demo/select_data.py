import sqlite3

conn = sqlite3.connect("test.db")   
cur = conn.cursor()                 

print(cur.execute("SELECT * FROM films").fetchall())

# cur.execute("SELECT * FROM films WHERE title = '' OR '1'='1'").fetchall()

keyword = "' OR '1'='1"   
cur.execute("SELECT * FROM films WHERE title = '" + keyword + "'").fetchall()

keyword = "' OR '1'='1"
cur.execute("SELECT * FROM films WHERE title = ?", [keyword]).fetchall()

