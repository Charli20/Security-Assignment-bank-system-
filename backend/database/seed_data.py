from decimal import Decimal

from .connection import SessionLocal

from .models import (
    Customer,
    Account,
    Transaction,
    FraudAlert,
    ExternalTransfer,
    LoginHistory,
    AuditLog
)


db = SessionLocal()


try:

    # ==================================================
    # OPTIONAL: CLEAR OLD SAMPLE DATA
    # ==================================================

    db.query(AuditLog).delete()
    db.query(LoginHistory).delete()
    db.query(ExternalTransfer).delete()
    db.query(FraudAlert).delete()
    db.query(Transaction).delete()
    db.query(Account).delete()
    db.query(Customer).delete()

    db.commit()



    # ==================================================
    # CREATE CUSTOMERS
    # ==================================================

    customer1 = Customer(

        username="alice",

        email="alice@gmail.com",

        password_hash="hashed_password",

        phone="0771234567",

        role="customer"

    )


    customer2 = Customer(

        username="bob",

        email="bob@gmail.com",

        password_hash="hashed_password",

        phone="0777654321",

        role="customer"

    )


    customer3 = Customer(

        username="admin",

        email="admin@bank.com",

        password_hash="admin_hash",

        phone="0779999999",

        role="admin"

    )


    db.add_all([
        customer1,
        customer2,
        customer3
    ])


    db.commit()



    # ==================================================
    # CREATE ACCOUNTS
    # ==================================================

    account1 = Account(

        customer_id=customer1.id,

        account_number="100000000001",

        account_type="Savings",

        balance=Decimal("500000.00"),

        currency="LKR",

        status="ACTIVE"

    )


    account2 = Account(

        customer_id=customer2.id,

        account_number="100000000002",

        account_type="Current",

        balance=Decimal("250000.00"),

        currency="LKR",

        status="ACTIVE"

    )


    account3 = Account(

        customer_id=customer1.id,

        account_number="100000000003",

        account_type="Savings",

        balance=Decimal("1000000.00"),

        currency="USD",

        status="ACTIVE"

    )


    db.add_all([
        account1,
        account2,
        account3
    ])


    db.commit()



    # ==================================================
    # CREATE TRANSACTIONS
    # ==================================================

    transaction1 = Transaction(

        transaction_id="TXN001",

        sender_account="100000000001",

        receiver_account="100000000002",

        receiver_bank=None,

        amount=Decimal("50000.00"),

        currency="LKR",

        transaction_type="TRANSFER",

        country="SRI_LANKA",

        transaction_count=1,

        status="SUCCESS",

        transaction_hash="HASH001"

    )


    transaction2 = Transaction(

        transaction_id="TXN002",

        sender_account="100000000002",

        receiver_account=None,

        receiver_bank=None,

        amount=Decimal("20000.00"),

        currency="LKR",

        transaction_type="WITHDRAWAL",

        country="SRI_LANKA",

        transaction_count=2,

        status="SUCCESS",

        transaction_hash="HASH002"

    )


    transaction3 = Transaction(

        transaction_id="TXN003",

        sender_account=None,

        receiver_account="100000000001",

        receiver_bank=None,

        amount=Decimal("100000.00"),

        currency="LKR",

        transaction_type="DEPOSIT",

        country="SRI_LANKA",

        transaction_count=1,

        status="SUCCESS",

        transaction_hash="HASH003"

    )


    # Fraud example

    transaction4 = Transaction(

        transaction_id="TXN004",

        sender_account="100000000003",

        receiver_account="999999999999",

        receiver_bank="BANK001",

        amount=Decimal("600000.00"),

        currency="USD",

        transaction_type="TRANSFER",

        country="HIGH_RISK",

        transaction_count=10,

        status="BLOCKED",

        transaction_hash="HASH004"

    )


    db.add_all([

        transaction1,
        transaction2,
        transaction3,
        transaction4

    ])


    db.commit()



    # ==================================================
    # CREATE FRAUD ALERT
    # ==================================================

    fraud_alert = FraudAlert(

        transaction_id=transaction4.id,

        risk_score=Decimal("95.00"),

        risk_level="HIGH",

        reason="Large transaction amount and suspicious country",

        action_taken="BLOCKED"

    )


    db.add(fraud_alert)

    db.commit()



    # ==================================================
    # CREATE EXTERNAL BANK TRANSFER
    # ==================================================

    external_transfer = ExternalTransfer(

        transaction_id=transaction4.id,

        bank_code="BANK001",

        receiver_account="999999999999",

        digital_signature="SIGNED_RSA_HASH",

        certificate="CERT_BANK001_RSA",

        status="SUCCESS"

    )


    db.add(external_transfer)

    db.commit()



    # ==================================================
    # CREATE LOGIN HISTORY
    # ==================================================

    login1 = LoginHistory(

        customer_id=customer1.id,

        ip_address="192.168.1.10",

        status="SUCCESS"

    )


    login2 = LoginHistory(

        customer_id=customer2.id,

        ip_address="192.168.1.20",

        status="FAILED"

    )


    db.add_all([

        login1,
        login2

    ])


    db.commit()



    # ==================================================
    # CREATE AUDIT LOGS
    # ==================================================

    audit1 = AuditLog(

        action="USER_REGISTER",

        username="alice"

    )


    audit2 = AuditLog(

        action="TRANSFER_CREATED",

        username="alice"

    )


    audit3 = AuditLog(

        action="FRAUD_BLOCKED",

        username="admin"

    )


    db.add_all([

        audit1,
        audit2,
        audit3

    ])


    db.commit()



    print("Banking sample data inserted successfully!")



except Exception as error:

    db.rollback()

    print("Error inserting sample data:")
    print(error)



finally:

    db.close()