import sqlite3
from contextlib import contextmanager
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "study_planner.db"


@contextmanager
def get_connection():
    """Open the database, save changes on success, and always close it."""
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        with connection:
            yield connection
    finally:
        connection.close()


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS subjects (
                subject_id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject_name TEXT UNIQUE NOT NULL,
                teacher TEXT,
                credits TEXT,
                chapters TEXT
            )""")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS subject_details (
                subject_id INTEGER NOT NULL,
                key TEXT NOT NULL,
                value TEXT,
                PRIMARY KEY (subject_id, key),
                FOREIGN KEY (subject_id)
                    REFERENCES subjects(subject_id) ON DELETE CASCADE
            )""")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                task_id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject_id INTEGER,
                assignment TEXT NOT NULL,
                chapter TEXT,
                deadline TEXT,
                time REAL DEFAULT 0,
                completed INTEGER DEFAULT 0,
                category TEXT,
                FOREIGN KEY (subject_id)
                    REFERENCES subjects(subject_id) ON DELETE SET NULL
            )""")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS study_sessions (
                session_id INTEGER PRIMARY KEY AUTOINCREMENT,
                subject_id INTEGER,
                duration REAL,
                session_date TEXT,
                FOREIGN KEY (subject_id)
                    REFERENCES subjects(subject_id) ON DELETE SET NULL
            )""")
