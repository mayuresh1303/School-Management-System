import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).with_name("school.db")

def connection():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    return db

def init_db():
    with connection() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS students(
          id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, class_name TEXT NOT NULL,
          roll_no TEXT NOT NULL UNIQUE, guardian TEXT, phone TEXT);
        CREATE TABLE IF NOT EXISTS teachers(
          id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, subject TEXT NOT NULL, phone TEXT);
        CREATE TABLE IF NOT EXISTS attendance(
          id INTEGER PRIMARY KEY AUTOINCREMENT, student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
          attendance_date TEXT NOT NULL, status TEXT NOT NULL CHECK(status IN ('Present','Absent','Late')),
          UNIQUE(student_id,attendance_date));
        CREATE TABLE IF NOT EXISTS fees(
          id INTEGER PRIMARY KEY AUTOINCREMENT, student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
          amount REAL NOT NULL CHECK(amount>0), paid_on TEXT NOT NULL, note TEXT);
        """)

def query(sql, args=(), one=False):
    with connection() as db:
        rows = db.execute(sql,args).fetchall()
        return (dict(rows[0]) if rows else None) if one else [dict(r) for r in rows]

def execute(sql,args=()):
    with connection() as db:
        return db.execute(sql,args).lastrowid
