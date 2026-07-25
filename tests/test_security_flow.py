from backend.database.connection import SessionLocal
from backend.database.models import Customer, Transaction

from backend.authentication.password_hash import (
    hash_password,
    verify_password
)

from backend.external_bank.digital_signature import (
    DigitalSignature
)

from backend.fraud_detection.fraud_engine import (
    FraudEngine
)


db = SessionLocal()


print("==============================")
print("BANK SECURITY SYSTEM TEST")
print("==============================")


# ==============================
# INITIALIZE SERVICES
# ==============================

fraud_engine = FraudEngine()

signature_service = DigitalSignature(
    private_key="PRIVATE_KEY",
    public_key="PUBLIC_KEY"
)


# ==============================
# 1. USER REGISTRATION
# ==============================

username = "manjitha_test"
password = "manjitha12345"

hashed_password = hash_password(password)


customer = Customer(
    username=username,
    email="manjitha@test.com",
    password_hash=hashed_password,
    phone="0771923567"
)


db.add(customer)
db.commit()
db.refresh(customer)


print("\nCustomer Created")
print(customer.username)



# ==============================
# 2. CHECK PASSWORD STORAGE
# ==============================

saved_customer = db.query(Customer).filter(
    Customer.username == username
).first()


print("\nStored Password Hash:")
print(saved_customer.password_hash)


print("\nPassword Verification:")

print(
    verify_password(
        password,
        saved_customer.password_hash
    )
)



# ==============================
# 3. CREATE TRANSACTION
# ==============================


transaction_data = {

    "transaction_id": "TX10001",

    "sender_account": "ACC1001",

    "receiver_account": "ACC2002",

    "receiver_bank": "BANK001",

    "amount": 50000,

    "currency": "LKR",

    "transaction_type": "TRANSFER",

    "country": "SRI_LANKA",

    "transaction_count": 1
}



print("\nTransaction Created")

print(transaction_data)



# ==============================
# 4. FRAUD DETECTION
# ==============================


fraud_result = fraud_engine.check_transaction(
    transaction_data
)


print("\nFraud Result")

print(fraud_result)



# ==============================
# 5. DIGITAL SIGNATURE
# ==============================


message = (
    "Transfer "
    + str(transaction_data["amount"])
)


signature = signature_service.generate_signature(
    message
)


print("\nDigital Signature Generated")

print(signature)



verified = signature_service.verify_signature(
    message,
    signature
)


print("\nSignature Verification")

print(verified)



# ==============================
# 6. SAVE TRANSACTION
# ==============================


transaction = Transaction(

    transaction_id="TX10001",

    sender_account="ACC1001",

    receiver_account="ACC2002",

    receiver_bank="BANK001",

    amount=50000,

    currency="LKR",

    transaction_type="TRANSFER",

    country="SRI_LANKA",

    status="SUCCESS"

)


db.add(transaction)

db.commit()


print("\nTransaction Saved")



# ==============================
# CLOSE DATABASE
# ==============================

db.close()


print("\nSYSTEM TEST COMPLETE")