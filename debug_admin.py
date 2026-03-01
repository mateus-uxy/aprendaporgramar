import os
import sys

# SET ENVIRONMENT VARIABLE BEFORE IMPORTS
os.environ["DATABASE_URL"] = "sqlite:///./backend/sql_app.db"
sys.path.append(os.path.join(os.getcwd(), 'backend'))

import models
import database
import auth
from sqlalchemy.orm import Session

def check_admin():
    db = database.SessionLocal()
    try:
        user = db.query(models.User).filter(models.User.email == "admin@pylearn.com").first()
        if not user:
            print("User admin@pylearn.com not found!")
            return
        
        print(f"User found: {user.email}")
        print(f"Is Admin: {user.is_admin}")
        print(f"Tier: {user.subscription_tier}")
        
        # Test password
        password = "admin123"
        is_correct = auth.verify_password(password, user.hashed_password)
        print(f"Password 'admin123' verification: {is_correct}")
        
        if not is_correct:
             print("Hash in DB:", user.hashed_password)
             new_hash = auth.get_password_hash(password)
             print("Hash generated now:", new_hash)
             
    finally:
        db.close()

if __name__ == "__main__":
    check_admin()
