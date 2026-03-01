import sys
import os
from sqlalchemy import text
from sqlalchemy.orm import Session

# Add backend to path
sys.path.append(os.path.join(os.getcwd(), 'backend'))

import models, database

db = database.SessionLocal()
try:
    print("--- USUÁRIOS ---")
    users = db.query(models.User).order_by(models.User.id).all()
    for u in users:
        print(f"ID: {u.id} | Email: {u.email} | XP: {u.xp} | Admin: {u.is_admin}")
    
    print("\n--- PROGRESSO RECENTE ---")
    progs = db.query(models.Progress).order_by(models.Progress.id.desc()).limit(15).all()
    for p in progs:
        lesson = db.query(models.Lesson).filter(models.Lesson.id == p.lesson_id).first()
        user = db.query(models.User).filter(models.User.id == p.user_id).first()
        email = user.email if user else "Unknown"
        title = lesson.title if lesson else f"ID {p.lesson_id}"
        print(f"ID: {p.id} | User: {email} | Lesson: {title} | Date: {p.completed_at}")

finally:
    db.close()
