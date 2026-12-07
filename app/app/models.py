"""Database schema (SQLite) for the placement portal."""
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL, usn TEXT, branch TEXT, cgpa REAL);
CREATE TABLE IF NOT EXISTS sessions(token TEXT PRIMARY KEY, student_id INTEGER, created_at TEXT);
CREATE TABLE IF NOT EXISTS companies(
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, role TEXT, package_lpa REAL, min_cgpa REAL, drive_date TEXT);
CREATE TABLE IF NOT EXISTS applications(
    id INTEGER PRIMARY KEY, student_id INTEGER, company_id INTEGER, status TEXT DEFAULT 'applied');
"""


def get_db(path):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(path):
    conn = get_db(path)
    conn.executescript(SCHEMA)
    conn.commit()
    conn.close()
