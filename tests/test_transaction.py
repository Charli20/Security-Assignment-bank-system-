from backend.database.connection import SessionLocal
from backend.database.database_service import DatabaseService


from backend.transaction.deposit import Deposit
from backend.transaction.withdrawal import Withdrawal
from backend.transaction.transfer import Transfer

from backend.transaction.transaction_service import TransactionService
from backend.transaction.validation import TransactionValidator

from backend.fraud_detection.fraud_engine import FraudEngine



# ---------------------------------------
# DATABASE CONNECTION
# ---------------------------------------

db = SessionLocal()

database = DatabaseService(db)



# ---------------------------------------
# SERVICES
# ---------------------------------------

fraud_engine = FraudEngine()


transaction_service = TransactionService(
    database=database,
    fraud_engine=fraud_engine
)


validator = TransactionValidator()



# ---------------------------------------
# TRANSACTION MODULES
# ---------------------------------------

deposit_service = Deposit(
    transaction_service,
    database,
    validator
)


withdraw_service = Withdrawal(
    transaction_service,
    database,
    validator
)


transfer_service = Transfer(
    transaction_service,
    database
)



# ---------------------------------------
# CREATE CUSTOMERS
# ---------------------------------------

customer1 = database.create_customer(

    username="bob_test002",

    email="bob_test002@test.com",

    password_hash="hash123"

)


customer2 = database.create_customer(

    username="john_test002",

    email="john_test002@test.com",

    password_hash="hash123"

)



# ---------------------------------------
# CREATE ACCOUNTS
# ---------------------------------------


account1 = database.create_account(

    customer_id=customer1.id,

    account_number="40000001",

    account_type="SAVINGS",

    balance=50000

)



account2 = database.create_account(

    customer_id=customer2.id,

    account_number="40000002",

    account_type="SAVINGS",

    balance=10000

)



print("\n====================")
print("INITIAL BALANCES")
print("====================")


print(
    account1.account_number,
    database.get_balance(account1.account_number)
)


print(
    account2.account_number,
    database.get_balance(account2.account_number)
)



# ---------------------------------------
# TEST DEPOSIT
# ---------------------------------------


print("\n====================")
print("TEST DEPOSIT")
print("====================")


result = deposit_service.deposit_money(

    account_number="40000001",

    amount=5000

)


print(result)


print(

"New Balance:",

database.get_balance("40000001")

)



# ---------------------------------------
# TEST WITHDRAWAL
# ---------------------------------------


print("\n====================")
print("TEST WITHDRAWAL")
print("====================")


result = withdraw_service.withdraw_money(

    account_number="40000001",

    amount=3000

)


print(result)



print(

"New Balance:",

database.get_balance("40000001")

)



# ---------------------------------------
# TEST INTERNAL TRANSFER
# ---------------------------------------


print("\n====================")
print("TEST INTERNAL TRANSFER")
print("====================")



result = transfer_service.internal_transfer(

    sender_account="40000001",

    receiver_account="40000002",

    amount=10000

)



print(result)



print(

"Sender Balance:",

database.get_balance("40000001")

)



print(

"Receiver Balance:",

database.get_balance("40000002")

)



# ---------------------------------------
# TEST EXTERNAL TRANSFER
# ---------------------------------------


print("\n====================")
print("TEST EXTERNAL TRANSFER")
print("====================")



result = transfer_service.external_transfer(

    sender_account="40000001",

    bank_code="BOC",

    receiver_account="EXT123456",

    amount=2000

)


print(result)



# ---------------------------------------
# SHOW TRANSACTION HISTORY
# ---------------------------------------


print("\n====================")
print("ALL TRANSACTIONS")
print("====================")



transactions = database.get_all_transactions()



for t in transactions:


    print(

        "ID:",
        t.transaction_id,


        "TYPE:",
        t.transaction_type,


        "AMOUNT:",
        t.amount,


        "STATUS:",
        t.status,


        "TIME:",
        t.transaction_time

    )



db.close()