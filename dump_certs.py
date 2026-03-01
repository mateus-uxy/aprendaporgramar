import sys
sys.path.append('c:/Users/Servidor/Desktop/aprendarprogramar/backend')
from database import SessionLocal
from models import Certificate

db = SessionLocal()
certs = db.query(Certificate).all()
print("Certificados no BD:")
for c in certs:
    print(f"ID: {c.id}, User ID: {c.user_id}, Module: {c.module_id}, Status: {c.status}")
