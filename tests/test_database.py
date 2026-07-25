from backend.database.connection import SessionLocal
from backend.database.database_service import DatabaseService


db = SessionLocal()

service = DatabaseService(db)


customer = service.create_customer(
    username="chalidu",
    email="chaliduw@test.com",
    password_hash="hashed_password",
    phone="0766503910"
)


print("Customer ID:", customer.id)
print("Username:", customer.username)



account = service.create_account(
    customer_id=customer.id,
    account_number="10000030",
    account_type="SAVINGS",
    balance=50000
)


print("Account Number:", account.account_number)
print("Balance:", account.balance)


db.close()
