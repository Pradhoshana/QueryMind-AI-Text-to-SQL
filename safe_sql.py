"""Runs model-written SQL with several layers of protection."""
import sqlite3, time
from pathlib import Path

ALLOWED = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ,
           sqlite3.SQLITE_FUNCTION, sqlite3.SQLITE_RECURSIVE}

def run_query(sql, db="sales.db", max_rows=200, timeout=3.0):
    # 1. The file is opened read-only.
    con = sqlite3.connect(Path(db).resolve().as_uri() + "?mode=ro", uri=True)
    try:
        # 2. SQLite itself refuses anything other than reading.
        con.set_authorizer(lambda action, *_: sqlite3.SQLITE_OK if action in ALLOWED
                           else sqlite3.SQLITE_DENY)
        # 3. Slow queries are stopped.
        end = time.monotonic() + timeout
        con.set_progress_handler(lambda: time.monotonic() > end, 1000)
        cur = con.execute(sql)  # 4. execute() allows only one statement.
        if cur.description is None:
            raise ValueError("Not a SELECT query")
        columns = [c[0] for c in cur.description]
        return columns, cur.fetchmany(max_rows)  # 5. Row limit.
    finally:
        con.close()
