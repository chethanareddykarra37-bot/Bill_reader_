import os, sqlite3
from contextlib import contextmanager
import pandas as pd

PATH = os.getenv("BILLS_DB", "bills.db")

@contextmanager
def connect():
    con = sqlite3.connect(PATH)
    con.execute("PRAGMA foreign_keys=ON")
    try:
        with con:
            yield con
    finally:
        con.close()

def init():
    with connect() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS bills(id INTEGER PRIMARY KEY, shop TEXT, date TEXT,
          total REAL, category TEXT, sha TEXT, phash TEXT, image BLOB);
        CREATE TABLE IF NOT EXISTS items(bill_id INTEGER REFERENCES bills(id) ON DELETE CASCADE,
          name TEXT, quantity REAL, price REAL);""")

def save(bill, items, bill_id=None, sha=None, phash=None, image=None):
    values = (bill["shop"], bill["date"], bill["total"], bill["category"])
    with connect() as c:
        if bill_id is None:
            bill_id = c.execute("INSERT INTO bills(shop,date,total,category,sha,phash,image) VALUES(?,?,?,?,?,?,?)",
                                values + (sha, phash, image)).lastrowid
        else:
            c.execute("UPDATE bills SET shop=?,date=?,total=?,category=? WHERE id=?", values + (bill_id,))
            c.execute("DELETE FROM items WHERE bill_id=?", (bill_id,))
        c.executemany("INSERT INTO items VALUES(?,?,?,?)",
                      [(bill_id, i["name"], i["quantity"], i["price"]) for i in items])
    return bill_id

def query(sql, params=()):
    with connect() as c:
        return pd.read_sql_query(sql, c, params=params)

def bills():
    return query("SELECT id,shop,date,total,category,sha,phash FROM bills ORDER BY date DESC,id DESC")

def items(bill_id=None):
    if bill_id is None:
        return query("SELECT bill_id,name,quantity,price FROM items")
    return query("SELECT name,quantity,price FROM items WHERE bill_id=?", (bill_id,))

def image(bill_id):
    with connect() as c:
        return c.execute("SELECT image FROM bills WHERE id=?", (bill_id,)).fetchone()[0]

def delete(bill_id):
    with connect() as c:
        c.execute("DELETE FROM bills WHERE id=?", (bill_id,))
