from backend.database.connection import SessionLocal
from backend.database.models import Customer
from backend.authentication.password_hash import hash_password


db = SessionLocal()


admin_user = Customer(
    username="ADMIN",
    email="admin@bank.com",
    password_hash=hash_password("@Admin123"),
    role="admin"
)


db.add(admin_user)
db.commit()
db.close()


print("Admin account created successfully")