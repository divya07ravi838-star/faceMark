"""db.py - SQLite helpers shared by enroll.py and recognize.py."""
import sqlite3
import numpy as np

DB_PATH = "attendance.db"


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Create the tables if they don't exist yet."""
    with get_conn() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS students (
                   id        INTEGER PRIMARY KEY AUTOINCREMENT,
                   name      TEXT NOT NULL,
                   roll_no   TEXT NOT NULL UNIQUE,
                   encodings BLOB NOT NULL   -- n x 128 float64 array, as bytes
               )"""
        )
        conn.execute(
            """CREATE TABLE IF NOT EXISTS attendance (
                   id         INTEGER PRIMARY KEY AUTOINCREMENT,
                   student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
                   date       TEXT NOT NULL,      -- YYYY-MM-DD
                   time       TEXT NOT NULL,      -- HH:MM:SS
                   confidence REAL,
                   UNIQUE (student_id, date)      -- one mark per student per day
               )"""
        )


def add_student(name, roll_no, encodings):
    """Save a student with their face encodings. Returns False if the roll no. exists."""
    blob = np.asarray(encodings, dtype=np.float64).tobytes()
    try:
        with get_conn() as conn:
            conn.execute(
                "INSERT INTO students (name, roll_no, encodings) VALUES (?, ?, ?)",
                (name, roll_no, blob),
            )
        return True
    except sqlite3.IntegrityError:
        return False


def load_students():
    """Return a list of (id, name, roll_no, encodings) with encodings shaped (n, 128)."""
    with get_conn() as conn:
        rows = conn.execute("SELECT id, name, roll_no, encodings FROM students").fetchall()
    return [
        (sid, name, roll, np.frombuffer(blob, dtype=np.float64).reshape(-1, 128))
        for sid, name, roll, blob in rows
    ]
