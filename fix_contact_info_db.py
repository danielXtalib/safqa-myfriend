"""
SAFQA - Fix contact info stored in DB FAQs (category: contact)

Support page reads FAQs from SQLite. If the DB was seeded before, changing seed.py
won't update existing rows. This script updates the contact phone number in the
stored FAQ answers.

Run:
  python fix_contact_info_db.py
"""

from __future__ import annotations

import os
import sqlite3

ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(ROOT, "safqa.db")

PHONE = "0919981147"
EMAIL = "support@safqa.ly"


def main() -> None:
    if not os.path.exists(DB_PATH):
        raise SystemExit(f"DB not found: {DB_PATH}")

    conn = sqlite3.connect(DB_PATH)
    try:
        cur = conn.cursor()

        a_ar = (
            "يمكنك التواصل معنا عبر:\n"
            "- الدردشة المباشرة (24/7)\n"
            f"- البريد: {EMAIL}\n"
            f"- الهاتف: {PHONE}"
        )
        a_en = (
            "You can reach us via:\n"
            "- Live chat (24/7)\n"
            f"- Email: {EMAIL}\n"
            f"- Phone: {PHONE}"
        )

        cur.execute(
            "UPDATE faqs SET a_ar = ?, a_en = ? WHERE category = 'contact' AND (q_en LIKE '%contact%' OR q_ar LIKE '%تواصل%')",
            (a_ar, a_en),
        )

        # Also update any other contact answers containing the old phone
        cur.execute(
            "UPDATE faqs SET a_ar = REPLACE(a_ar, '091-123-4567', ?), a_en = REPLACE(a_en, '091-123-4567', ?) WHERE category = 'contact'",
            (PHONE, PHONE),
        )

        conn.commit()
        print(f"[OK] Updated contact FAQ phone to {PHONE}.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()

