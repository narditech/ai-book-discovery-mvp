"""SQLite event store: attribution, idempotent reservations, feedback."""
import sqlite3, pathlib
DB=pathlib.Path(__file__).with_name("events.db")
def conn():
    c=sqlite3.connect(DB); c.execute("""CREATE TABLE IF NOT EXISTS events(
      idempotency_key TEXT PRIMARY KEY, kind TEXT, book_id TEXT, source TEXT, region TEXT)""")
    return c
def record(key,kind,book_id,source,region="Northeast") -> bool:
    """Idempotent: a retry/double-tap never duplicates a reservation or sale."""
    c=conn(); cur=c.execute("INSERT OR IGNORE INTO events VALUES (?,?,?,?,?)",(key,kind,book_id,source,region))
    c.commit(); return cur.rowcount==1
def conversion_by_source():
    c=conn(); rows=c.execute("""SELECT source,
      SUM(kind='click'), SUM(kind='purchase') FROM events GROUP BY source""").fetchall()
    return {s:{"clicks":cl,"purchases":p,"conversion":round(p/cl,3) if cl else 0} for s,cl,p in rows}
