from backend.database.connection import SessionLocal
from backend.database.models import Customer
from backend.authentication.password_hash import hash_password


def ensure_admin_user():
    db = SessionLocal()
    try:
        admin = db.query(Customer).filter(Customer.username == "admin").first()
        if admin:
            return admin

        admin = Customer(
            username="admin",
            email="admin@securebank.com",
            password_hash=hash_password("Admin@123"),
            phone="0000000000",
            role="admin"
        )
        db.add(admin)
        db.commit()
        db.refresh(admin)
        return admin
    finally:
        db.close()
