import sqlite3
import pandas as pd
from config import DATABASE_FILE, EXPORT_FILE


def create_database():
    """
    สร้าง database และ table followups
    """

    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS followups (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lead_id INTEGER,
            name TEXT,
            email TEXT UNIQUE,
            phone TEXT,
            interest TEXT,
            lead_status TEXT,
            created_date TEXT,
            last_contact_date TEXT,
            replied TEXT,
            followup_step TEXT,
            followup_message TEXT,
            need_sales_call INTEGER
        )
    """)

    conn.commit()
    conn.close()

    print("Database checked/created successfully")


def save_followups_to_database(df):
    """
    บันทึกข้อมูล follow-up ลง database
    """

    if df.empty:
        print("No follow-up data to save")
        return

    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()

    saved_count = 0

    for _, row in df.iterrows():
        try:
            cursor.execute("""
                INSERT OR REPLACE INTO followups
                (lead_id, name, email, phone, interest, lead_status, created_date,
                 last_contact_date, replied, followup_step, followup_message, need_sales_call)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                row["lead_id"],
                row["name"],
                row["email"],
                row["phone"],
                row["interest"],
                row["lead_status"],
                str(row["created_date"]),
                str(row["last_contact_date"]),
                row["replied"],
                row["followup_step"],
                row["followup_message"],
                int(row["need_sales_call"])
            ))

            saved_count += 1

        except sqlite3.Error as error:
            print(f"Database save error: {error}")

    conn.commit()
    conn.close()

    print(f"Saved {saved_count} follow-up records to database")


def export_followups_to_csv():
    """
    Export follow-up data จาก database เป็น CSV
    """

    conn = sqlite3.connect(DATABASE_FILE)

    df = pd.read_sql_query(
        "SELECT * FROM followups ORDER BY need_sales_call DESC, lead_status DESC",
        conn
    )

    conn.close()

    df.to_csv(EXPORT_FILE, index=False, encoding="utf-8-sig")

    print(f"Follow-up data exported to CSV: {EXPORT_FILE}")