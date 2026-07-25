from backend.database.connection import SessionLocal
from backend.database.models import Customer, LoginHistory
from backend.authentication.password_hash import hash_password, verify_password


db = SessionLocal()


print("==============================")
print("LOGIN HISTORY TEST")
print("==============================")


# -------------------------------
# Create user
# -------------------------------

username = "login_test"

password = "Password123"


hashed = hash_password(password)


customer = Customer(
    username=username,
    email="login@test.com",
    password_hash=hashed,
    phone="0771111111"
)


db.add(customer)
db.commit()
db.refresh(customer)


print("\nUser Created")
print(customer.username)



# -------------------------------
# Simulate Login
# -------------------------------

input_password = "Password123"


login_result = verify_password(
    input_password,
    customer.password_hash
)


print("\nPassword Verification")
print(login_result)



if login_result:

    login = LoginHistory(

        customer_id=customer.id,

        ip_address="127.0.0.1",

        status="SUCCESS"

    )


else:

    login = LoginHistory(

        customer_id=customer.id,

        ip_address="127.0.0.1",

        status="FAILED"

    )



db.add(login)

db.commit()



print("\nLogin History Saved")



# -------------------------------
# Check database
# -------------------------------

records = db.query(LoginHistory).all()


print("\nLogin History Records")


for record in records:

    print("----------------")

    print(
        "Customer ID:",
        record.customer_id
    )

    print(
        "IP:",
        record.ip_address
    )

    print(
        "Status:",
        record.status
    )


db.close()


print("\nTEST COMPLETE")