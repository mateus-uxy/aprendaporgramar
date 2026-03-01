import sys
import os

# SET ENVIRONMENT VARIABLE BEFORE IMPORTS
os.environ["DATABASE_URL"] = "sqlite:///./backend/sql_app.db"

# Add backend to path
sys.path.append(os.path.join(os.getcwd(), 'backend'))

import models
import database
from sqlalchemy.orm import Session

def fix():
    from main import populate_mock_data
    print(f"DATABASE URL: {database.SQLALCHEMY_DATABASE_URL}")
    print("Criando tabelas...")
    models.Base.metadata.create_all(bind=database.engine)
    
    db = database.SessionLocal()
    try:
        from main import populate_mock_data
        print("Populando dados...")
        populate_mock_data(db)
        print("Concluído!")
    except Exception as e:
        print(f"Erro ao popular: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    fix()
