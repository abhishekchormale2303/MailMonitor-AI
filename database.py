
import sqlite3

DB_NAME = "mailmonitor.db"


def create_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emails (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            gmail_id TEXT UNIQUE,
            subject TEXT,
            sender TEXT,
            received_date TEXT,
            category TEXT,
            company TEXT,
            role TEXT,
            deadline TEXT,
            summary TEXT,
            priority TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_email(email_data):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO emails (
            gmail_id, subject, sender, received_date,
            category, company, role, deadline, summary, priority
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        email_data.get("gmail_id"),
        email_data.get("subject"),
        email_data.get("sender"),
        email_data.get("received_date"),
        email_data.get("category"),
        email_data.get("company"),
        email_data.get("role"),
        email_data.get("deadline"),
        email_data.get("summary"),
        email_data.get("priority")
    ))

    conn.commit()
    conn.close()


def get_all_emails():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM emails ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows

def create_applications_table():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            role TEXT NOT NULL,
            application_date TEXT,
            status TEXT DEFAULT 'Applied',
            interview_date TEXT,
            notes TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_application(company, role, application_date, status, interview_date, notes):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO applications (
            company, role, application_date, status, interview_date, notes
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (company, role, application_date, status, interview_date, notes))

    conn.commit()
    conn.close()


def get_all_applications():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM applications ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()
    return rows

def update_application_status(application_id, new_status):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE applications
        SET status = ?
        WHERE id = ?
    """, (new_status, application_id))

    conn.commit()
    conn.close()
def delete_application(application_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM applications
        WHERE id = ?
    """, (application_id,))

    conn.commit()
    conn.close()


def email_exists(gmail_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT 1 FROM emails WHERE gmail_id = ?",
        (gmail_id,)
    )

    result = cursor.fetchone()
    conn.close()

    return result is not None