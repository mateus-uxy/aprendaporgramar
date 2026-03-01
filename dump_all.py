import sqlite3
import os

db_path = os.path.join("backend", "sql_app.db")
if not os.path.exists(db_path):
    print("DB not found at", db_path)
    exit()

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("--- ALL MODULES ---")
cursor.execute("SELECT id, title, abbreviation, \"order\" FROM modules")
modules = cursor.fetchall()
for m in modules:
    print(f"ID: {m[0]} | Title: {m[1]} | Abbr: {m[2]} | Order: {m[3]}")

print("\n--- FIRST LESSON OF EACH MODULE ---")
for m in modules:
    cursor.execute("SELECT id, title, \"order\", content FROM lessons WHERE module_id = ? ORDER BY \"order\" LIMIT 1", (m[0],))
    lesson = cursor.fetchone()
    if lesson:
        print(f"Mod ID {m[0]} -> Lesson ID: {lesson[0]} | Title: {lesson[1]} | Order: {lesson[2]}")
        print(f"Content (snippet): {lesson[3][:100]}...")
    else:
        print(f"Mod ID {m[0]} -> NO LESSONS")

conn.close()
