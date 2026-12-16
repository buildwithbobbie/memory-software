import sqlite3
def open_db():
    c=sqlite3.connect(":memory:")
    c.row_factory=sqlite3.Row
    c.execute("CREATE TABLE career_applications (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL, applying_for TEXT CHECK(applying_for IS NULL OR applying_for IN ('hospital_companion','call_support','marketing')))")
    return c
def insert(c,data):
    row=c.execute("INSERT INTO career_applications (name,email,applying_for) VALUES (?,?,?)",(data["name"],data["email"],data.get("applying_for")))
    c.commit()
    return row.lastrowid
def rows(c):
    return [dict(r) for r in c.execute("SELECT id,name,email,applying_for FROM career_applications")]
