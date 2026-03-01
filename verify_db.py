import sqlite3
import os
import time

def verify():
    db_path = 'backend/sql_app.db'
    if not os.path.exists(db_path):
        print(f"Error: {db_path} does not exist!")
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        print("--- MODULES ---")
        cursor.execute("SELECT id, title, required_tier FROM modules ORDER BY [order]")
        modules = cursor.fetchall()
        for m in modules:
            print(f"ID: {m[0]}, Title: {m[1]}, Tier: {m[2]}")
            
        print("\n--- LESSONS COUNT PER MODULE ---")
        cursor.execute("SELECT module_id, COUNT(*) FROM lessons GROUP BY module_id")
        counts = cursor.fetchall()
        for c in counts:
            print(f"Module ID: {c[0]}, Lessons: {c[1]}")
            
        print("\n--- ADMIN USER ---")
        cursor.execute("SELECT email, subscription_tier FROM users WHERE email='admin@pylearn.com'")
        admin = cursor.fetchone()
        if admin:
            print(f"Email: {admin[0]}, Tier: {admin[1]}")
        else:
            print("Admin user not found!")
    except sqlite3.OperationalError as e:
        print(f"Database error (likely empty/uninitialized): {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    verify()
