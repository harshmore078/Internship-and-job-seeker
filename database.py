import sqlite3
from contextlib import closing

DB = "tracker.db"
STATUSES = ["Applied", "Interview", "Selected", "Rejected"]


def run(query, values=()):
    """Run one SQL query, save changes and return any rows."""
    with closing(sqlite3.connect(DB)) as con, con:
        return con.execute(query, values).fetchall()


def init():
    run("""CREATE TABLE IF NOT EXISTS applications(
           job_id INTEGER PRIMARY KEY, title TEXT, company TEXT, status TEXT)""")


def save(job_id, title, company, status):
    # adds a new row, or replaces the old status of the same job
    run("INSERT OR REPLACE INTO applications VALUES (?,?,?,?)",
        (job_id, title, company, status))


def get_all():
    return run("SELECT job_id, title, company, status FROM applications")
