"""
Quick migration to add new columns, tables, and create admin user
"""
import sqlite3
import os
from werkzeug.security import generate_password_hash

DATABASE = os.environ.get("SAFQA_DB_PATH", "safqa.db")

conn = sqlite3.connect(DATABASE)
cur = conn.cursor()

# ============================================================
# USERS TABLE - Add columns
# ============================================================
cur.execute("PRAGMA table_info(users)")
user_columns = [col[1] for col in cur.fetchall()]

if 'is_admin' not in user_columns:
    print("[*] Adding is_admin column to users...")
    cur.execute('ALTER TABLE users ADD COLUMN is_admin INTEGER DEFAULT 0')
    conn.commit()
    print("[OK] Added is_admin column")
else:
    print("[OK] is_admin column already exists")

if 'is_blocked' not in user_columns:
    print("[*] Adding is_blocked column to users...")
    cur.execute('ALTER TABLE users ADD COLUMN is_blocked INTEGER DEFAULT 0')
    conn.commit()
    print("[OK] Added is_blocked column")
else:
    print("[OK] is_blocked column already exists")

if 'blocked_reason' not in user_columns:
    print("[*] Adding blocked_reason column to users...")
    cur.execute('ALTER TABLE users ADD COLUMN blocked_reason TEXT')
    conn.commit()
    print("[OK] Added blocked_reason column")
else:
    print("[OK] blocked_reason column already exists")

# ============================================================
# SUPPORT_TICKETS TABLE - Add admin_reply and replied_at columns
# ============================================================
cur.execute("PRAGMA table_info(support_tickets)")
ticket_columns = [col[1] for col in cur.fetchall()]

if 'admin_reply' not in ticket_columns:
    print("[*] Adding admin_reply column to support_tickets...")
    cur.execute('ALTER TABLE support_tickets ADD COLUMN admin_reply TEXT')
    conn.commit()
    print("[OK] Added admin_reply column")
else:
    print("[OK] admin_reply column already exists")

if 'replied_at' not in ticket_columns:
    print("[*] Adding replied_at column to support_tickets...")
    cur.execute('ALTER TABLE support_tickets ADD COLUMN replied_at TIMESTAMP')
    conn.commit()
    print("[OK] Added replied_at column")
else:
    print("[OK] replied_at column already exists")

# ============================================================
# NOTIFICATIONS TABLE - Create if not exists
# ============================================================
print("[*] Ensuring notifications table exists...")
cur.execute('''
    CREATE TABLE IF NOT EXISTS notifications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        message TEXT NOT NULL,
        type TEXT DEFAULT 'info',
        is_read INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
''')
conn.commit()
print("[OK] Notifications table ready")

# ============================================================
# CREATE ADMIN USER
# ============================================================
cur.execute("SELECT id FROM users WHERE email = ?", ('admin@safqa.ly',))
if cur.fetchone():
    print("[OK] Admin user already exists")
else:
    print("[*] Creating admin user...")
    password_hash = generate_password_hash('Admin@2026')
    cur.execute('''
        INSERT INTO users (first_name, last_name, email, phone, password_hash, is_admin, created_at)
        VALUES (?, ?, ?, ?, ?, ?, datetime('now'))
    ''', ('Adam', 'Tale', 'admin@safqa.ly', '0919981147', password_hash, 1))
    conn.commit()
    print("[OK] Created admin user")

conn.close()

print("\n" + "="*50)
print("Migration completed!")
print("="*50)
print("\nAdmin credentials:")
print("  Email: admin@safqa.ly")
print("  Password: Admin@2026")
print("="*50)
