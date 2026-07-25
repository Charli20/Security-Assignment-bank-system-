from backend.database.connection import SessionLocal
from backend.database.models import Customer
from backend.authentication.password_hash import hash_password, verify_password


db = SessionLocal()


# normal password entered by user
plain_password = "chalidu1234"


# create hashed password
hashed_password = hash_password(plain_password)


# create customer
customer = Customer(
    username="Minara",
    email="chali@test.com",
    password_hash=hashed_password,
    phone="0771234327"
)


db.add(customer)
db.commit()
db.refresh(customer)


print("Customer created")
print("ID:", customer.id)
print("Username:", customer.username)

print("\nStored password hash:")
print(customer.password_hash)


# check password verification

print("\nCorrect password:")
print(
    verify_password(
        plain_password,
        customer.password_hash
    )
)


print("\nWrong password:")
print(
    verify_password(
        "WrongPassword",
        customer.password_hash
    )
)


db.close()