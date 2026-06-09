import sys
import os
import bcrypt
from dotenv import load_dotenv

load_dotenv()

# Añadimos el directorio actual para que pueda importar módulos locales
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from database import SessionLocal
import models

def hash_password(password: str) -> str:
    pwd_bytes = password[:72].encode("utf-8")
    return bcrypt.hashpw(pwd_bytes, bcrypt.gensalt()).decode("utf-8")

def create_admin():
    db = SessionLocal()
    try:
        admin_email = "admin@uagrm.edu.bo"
        existing = db.query(models.Usuario).filter(models.Usuario.correo == admin_email).first()
        if existing:
            print(f"El usuario '{admin_email}' ya existe.")
            return

        new_admin = models.Usuario(
            nombre="Administrador Principal",
            correo=admin_email,
            password_hash=hash_password("admin123"),
            rol="ADMIN"
        )
        db.add(new_admin)
        db.commit()
        print(f"Usuario '{admin_email}' creado exitosamente con contraseña 'admin123' y rol ADMIN.")
    except Exception as e:
        print(f"Ocurrió un error al conectar o insertar en la base de datos:\n{e}")
    finally:
        db.close()

if __name__ == "__main__":
    create_admin()
