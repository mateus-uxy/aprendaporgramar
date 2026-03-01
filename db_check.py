import sqlite3
import os

db_path = 'backend/sql_app.db'
if not os.path.exists(db_path):
    db_path = 'sql_app.db'

if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM modules")
    print(f"Modules: {cur.fetchone()[0]}")
    cur.execute("SELECT COUNT(*) FROM lessons")
    print(f"Lessons: {cur.fetchone()[0]}")
    
    cur.execute("SELECT id, title, required_tier FROM modules")
    for row in cur.fetchall():
        print(f"Module {row[0]}: {row[1]} ({row[2]})")
    conn.close()
else:
    print(f"Database not found at {db_path}")
