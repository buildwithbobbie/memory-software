import sqlite3
def open_db():
    c=sqlite3.connect(":memory:")
    c.row_factory=sqlite3.Row
    c.execute("CREATE TABLE career_applications (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL)")
    return c
def insert(c,data):
    row=c.execute("INSERT INTO career_applications (name,email) VALUES (?,?)",(data["name"],data["email"]))
    c.commit()
    return row.lastrowid
def rows(c):
    return [dict(r) for r in c.execute("SELECT id,name,email FROM career_applications")]
