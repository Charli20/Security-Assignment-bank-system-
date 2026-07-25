from datetime import datetime
from sqlalchemy.orm import Session
from decimal import Decimal

from .models import (
    Customer,
    Account,
    Transaction,
    FraudAlert,
    ExternalTransfer,
    LoginHistory,
    AuditLog
)

from datetime import datetime
from sqlalchemy.orm import Session
from decimal import Decimal

from .models import (
    Customer,
    Account,
    Transaction,
    FraudAlert,
    ExternalTransfer,
    LoginHistory,
    AuditLog
)


class DatabaseService:

    def __init__(self, db: Session):
        self.db = db


    # ==========================================================
    # CUSTOMER MANAGEMENT
    # ==========================================================

    def create_customer(
        self,
        username,
        email,
        password_hash,
        phone=None,
        role="customer"
    ):

        customer = Customer(
            username=username,
            email=email,
            password_hash=password_hash,
            phone=phone,
            role=role,
            created_at=datetime.now()
        )

        self.db.add(customer)
        self.db.commit()
        self.db.refresh(customer)

        return customer



    def get_customer_by_id(self, customer_id):

        return (
            self.db.query(Customer)
            .filter(Customer.id == customer_id)
            .first()
        )



    def get_customer_by_username(self, username):

        return (
            self.db.query(Customer)
            .filter(Customer.username == username)
            .first()
        )



    def get_customer_by_email(self, email):

        return (
            self.db.query(Customer)
            .filter(Customer.email == email)
            .first()
        )



    def username_exists(self, username):

        return (
            self.db.query(Customer)
            .filter(Customer.username == username)
            .first()
            is not None
        )



    def email_exists(self, email):

        return (
            self.db.query(Customer)
            .filter(Customer.email == email)
            .first()
            is not None
        )



    def update_customer_profile(
        self,
        customer_id,
        phone=None,
        role=None
    ):

        customer = self.get_customer_by_id(customer_id)

        if customer:

            if phone:
                customer.phone = phone

            if role:
                customer.role = role


            self.db.commit()
            self.db.refresh(customer)


        return customer



    def get_all_customers(self):

        return self.db.query(Customer).all()



    def deactivate_customer(self, customer_id):

        customer = self.get_customer_by_id(customer_id)

        if customer:

            customer.role = "inactive"

            self.db.commit()


        return customer



    # ==========================================================
    # ADMIN USER CRUD
    # ==========================================================


    def update_customer(
        self,
        customer_id,
        username=None,
        email=None,
        role=None
    ):

        customer = self.get_customer_by_id(customer_id)


        if customer:

            if username:
                customer.username = username

            if email:
                customer.email = email

            if role:
                customer.role = role


            self.db.commit()
            self.db.refresh(customer)


        return customer



    def delete_customer(self, customer_id):

        customer = self.get_customer_by_id(customer_id)


        if customer:

            customer.role = "inactive"

            self.db.commit()
            self.db.refresh(customer)


        return customer




    # ==========================================================
    # ACCOUNT MANAGEMENT
    # ==========================================================


    def create_account(
        self,
        customer_id,
        account_number,
        account_type,
        balance=0,
        currency="LKR"
    ):

        account = Account(

            customer_id=customer_id,

            account_number=account_number,

            account_type=account_type,

            balance=balance,

            currency=currency,

            status="ACTIVE"

        )


        self.db.add(account)

        self.db.commit()

        self.db.refresh(account)


        return account




    def get_account(self, account_number):

        return (
            self.db.query(Account)
            .filter(Account.account_number == account_number)
            .first()
        )

    def get_balance(self,account_number):
        account = self.get_account(account_number)
        if not account:
            return Decimal("0")
        return Decimal(str(account.balance))


    def get_customer_accounts(self, customer_id):

        return (
            self.db.query(Account)
            .filter(Account.customer_id == customer_id)
            .all()
        )



    def get_all_accounts(self):

        return self.db.query(Account).all()



    def block_account(self, account_number):

        account = self.get_account(account_number)


        if account:

            account.status = "BLOCKED"

            self.db.commit()

            self.db.refresh(account)


        return account



    def activate_account(self, account_number):

        account = self.get_account(account_number)


        if account:

            account.status = "ACTIVE"

            self.db.commit()

            self.db.refresh(account)


        return account



    def update_balance(self, account_number, amount):

        account = self.get_account(account_number)


        if not account:

            return None


        amount = Decimal(str(amount))


        account.balance += amount


        self.db.commit()

        self.db.refresh(account)


        return account.balance




    # ==========================================================
    # TRANSACTION MANAGEMENT
    # ==========================================================


    # NEW ADMIN COMPATIBILITY METHOD
    def create_transaction(self, data):

        return self.save_transaction(data)



    def save_transaction(self, transaction):

        obj = Transaction(

            transaction_id=transaction.get("transaction_id"),

            sender_account=transaction.get("sender_account"),

            receiver_account=transaction.get("receiver_account"),

            receiver_bank=transaction.get("receiver_bank"),

            amount=transaction.get("amount"),

            currency=transaction.get("currency", "LKR"),

            transaction_type=transaction.get("transaction_type"),

            country=transaction.get("country", "SRI_LANKA"),

            transaction_count=transaction.get("transaction_count", 0),

            status=transaction.get("status", "SUCCESS"),

            transaction_hash=transaction.get("transaction_hash"),

            transaction_time=transaction.get(
                "transaction_time",
                datetime.now()
            )

        )


        self.db.add(obj)

        self.db.commit()

        self.db.refresh(obj)


        return obj




    def get_transaction_by_id(self, transaction_id):

        return (
            self.db.query(Transaction)
            .filter(
                Transaction.transaction_id == transaction_id
            )
            .first()
        )



    def get_transaction_by_database_id(self, transaction_id):

        return (
            self.db.query(Transaction)
            .filter(
                Transaction.id == transaction_id
            )
            .first()
        )



    def get_all_transactions(self):

        return self.db.query(Transaction).all()




    # ==========================================================
    # ADMIN TRANSACTION CRUD
    # ==========================================================


    def update_transaction(
        self,
        transaction_id,
        status=None,
        amount=None
    ):


        transaction = self.get_transaction_by_database_id(
            transaction_id
        )


        if transaction:


            if status is not None:
                transaction.status = status


            if amount is not None:
                transaction.amount = amount



            self.db.commit()

            self.db.refresh(transaction)



        return transaction

    # ==========================================================
    # ADMIN TRANSACTION DELETE
    # ==========================================================


    def delete_transaction(
        self,
        transaction_id
    ):

        transaction = self.get_transaction_by_database_id(
            transaction_id
        )


        if transaction:

            transaction.status = "DELETED"

            self.db.commit()

            self.db.refresh(transaction)


        return transaction




    # ==========================================================
    # ADMIN TRANSACTION FULL UPDATE
    # ==========================================================


    def update_transaction_full(
        self,
        transaction_id,
        data
    ):

        transaction = self.get_transaction_by_database_id(
            transaction_id
        )


        if transaction:


            if "sender_account" in data:

                transaction.sender_account = data["sender_account"]



            if "receiver_account" in data:

                transaction.receiver_account = data["receiver_account"]



            if "amount" in data:

                transaction.amount = data["amount"]



            if "status" in data:

                transaction.status = data["status"]



            if "transaction_type" in data:

                transaction.transaction_type = data["transaction_type"]



            self.db.commit()

            self.db.refresh(transaction)



        return transaction




    # ==========================================================
    # FRAUD MANAGEMENT
    # ==========================================================


    def save_fraud_log(
        self,
        transaction,
        fraud_result
    ):


        transaction_obj = self.save_transaction(
            transaction
        )


        alert = FraudAlert(

            transaction_id=transaction_obj.id,

            risk_score=fraud_result.get(
                "risk_score",
                0
            ),

            risk_level=fraud_result.get(
                "risk_level",
                "HIGH"
            ),

            reason=str(
                fraud_result.get(
                    "rule_matches",
                    "Fraud detected"
                )
            ),

            action_taken="BLOCKED",

            created_at=datetime.now()

        )


        self.db.add(alert)

        self.db.commit()

        self.db.refresh(alert)


        return alert




    def get_fraud_alerts(self):

        return self.db.query(FraudAlert).all()




    # ==========================================================
    # ADMIN FRAUD CRUD
    # ==========================================================


    def get_fraud_alert_by_id(
        self,
        alert_id
    ):

        return (
            self.db.query(FraudAlert)
            .filter(
                FraudAlert.id == alert_id
            )
            .first()
        )




    def create_fraud_alert(
        self,
        transaction_id,
        risk_score,
        risk_level,
        reason,
        action_taken
    ):


        alert = FraudAlert(

            transaction_id=transaction_id,

            risk_score=risk_score,

            risk_level=risk_level,

            reason=reason,

            action_taken=action_taken,

            created_at=datetime.now()

        )


        self.db.add(alert)

        self.db.commit()

        self.db.refresh(alert)


        return alert




    def update_fraud_alert(
        self,
        alert_id,
        risk_score=None,
        risk_level=None,
        action_taken=None
    ):


        alert = self.get_fraud_alert_by_id(
            alert_id
        )


        if alert:


            if risk_score is not None:

                alert.risk_score = risk_score



            if risk_level:

                alert.risk_level = risk_level



            if action_taken:

                alert.action_taken = action_taken



            self.db.commit()

            self.db.refresh(alert)



        return alert




    def delete_fraud_alert(
        self,
        alert_id
    ):


        alert = self.get_fraud_alert_by_id(
            alert_id
        )


        if alert:

            self.db.delete(alert)

            self.db.commit()



        return alert




    # ==========================================================
    # EXTERNAL TRANSFERS
    # ==========================================================


    def save_external_transfer(
        self,
        transfer_data
    ):


        transfer = ExternalTransfer(

            transaction_id=transfer_data.get(
                "transaction_id"
            ),

            bank_code=transfer_data.get(
                "bank_code"
            ),

            receiver_account=transfer_data.get(
                "receiver_account"
            ),

            digital_signature=transfer_data.get(
                "digital_signature"
            ),

            certificate=transfer_data.get(
                "certificate"
            ),

            status=transfer_data.get(
                "status",
                "PENDING"
            ),

            transfer_time=transfer_data.get(
                "transfer_time",
                datetime.utcnow()
            )

        )


        self.db.add(transfer)

        self.db.commit()

        self.db.refresh(transfer)


        return transfer




    # ==========================================================
    # LOGIN HISTORY
    # ==========================================================


    def save_login_history(
        self,
        customer_id,
        ip_address,
        status
    ):


        login = LoginHistory(

            customer_id=customer_id,

            ip_address=ip_address,

            status=status,

            login_time=datetime.now()

        )


        self.db.add(login)

        self.db.commit()

        self.db.refresh(login)


        return login




    def get_login_history(
        self,
        limit=100
    ):


        return (

            self.db.query(LoginHistory)

            .order_by(
                LoginHistory.login_time.desc()
            )

            .limit(limit)

            .all()

        )




    # ==========================================================
    # AUDIT LOGGING
    # ==========================================================


    def create_audit_log(
        self,
        action,
        username
    ):


        log = AuditLog(

            action=action,

            username=username,

            log_time=datetime.now()

        )


        self.db.add(log)

        self.db.commit()

        self.db.refresh(log)


        return log




    def get_audit_logs(
        self,
        limit=100
    ):


        return (

            self.db.query(AuditLog)

            .order_by(
                AuditLog.log_time.desc()
            )

            .limit(limit)

            .all()

        )
    # ==========================================================
    # ADMIN DASHBOARD COUNTS
    # ==========================================================


    def count_customers(self):

        return self.db.query(Customer).count()



    def count_accounts(self):

        return self.db.query(Account).count()



    def count_transactions(self):

        return self.db.query(Transaction).count()



    def count_fraud_alerts(self):

        return self.db.query(FraudAlert).count()



    # ==========================================================
    # GET CUSTOMER TOTAL BALANCE
    # ==========================================================


    def get_customer_balance(
        self,
        customer_id
    ):

        accounts = (
            self.db.query(Account)
            .filter(
                Account.customer_id == customer_id
            )
            .all()
        )


        if not accounts:
            return 0


        total_balance = Decimal("0")


        for account in accounts:

            total_balance += Decimal(
                str(account.balance)
            )


        return float(total_balance)
# ==========================================
# GET CUSTOMER BALANCE
# ==========================================


# class DatabaseService:

#     def __init__(self, db: Session):
#         self.db = db

#     # ==========================================================
#     # CUSTOMER MANAGEMENT
#     # ==========================================================

#     def create_customer(
#         self,
#         username,
#         email,
#         password_hash,
#         phone=None,
#         role="customer"
#     ):
#         customer = Customer(
#             username=username,
#             email=email,
#             password_hash=password_hash,
#             phone=phone,
#             role=role,
#             created_at=datetime.now()
#         )

#         self.db.add(customer)
#         self.db.commit()
#         self.db.refresh(customer)

#         return customer

#     def get_customer_by_id(self, customer_id):
#         return (
#             self.db.query(Customer)
#             .filter(Customer.id == customer_id)
#             .first()
#         )

#     def get_customer_by_username(self, username):
#         return (
#             self.db.query(Customer)
#             .filter(Customer.username == username)
#             .first()
#         )

#     def get_customer_by_email(self, email):
#         return (
#             self.db.query(Customer)
#             .filter(Customer.email == email)
#             .first()
#         )

#     def username_exists(self, username):
#         return (
#             self.db.query(Customer)
#             .filter(Customer.username == username)
#             .first()
#             is not None
#         )

#     def email_exists(self, email):
#         return (
#             self.db.query(Customer)
#             .filter(Customer.email == email)
#             .first()
#             is not None
#         )

#     def update_customer_profile(
#         self,
#         customer_id,
#         phone=None,
#         role=None
#     ):
#         customer = self.get_customer_by_id(customer_id)

#         if customer:
#             if phone:
#                 customer.phone = phone

#             if role:
#                 customer.role = role

#             self.db.commit()
#             self.db.refresh(customer)

#         return customer

#     def get_all_customers(self):
#         return self.db.query(Customer).all()

#     def deactivate_customer(self, customer_id):
#         customer = self.get_customer_by_id(customer_id)

#         if customer:
#             customer.role = "inactive"
#             self.db.commit()

#         return customer

#     # ==========================================================
#     # ADMIN USER CRUD
#     # ==========================================================

#     def update_customer(
#         self,
#         customer_id,
#         username=None,
#         email=None,
#         role=None
#     ):
#         customer = self.get_customer_by_id(customer_id)

#         if customer:
#             if username:
#                 customer.username = username

#             if email:
#                 customer.email = email

#             if role:
#                 customer.role = role

#             self.db.commit()
#             self.db.refresh(customer)

#         return customer

#     def delete_customer(self, customer_id):
#         customer = self.get_customer_by_id(customer_id)

#         if customer:
#             # Safe delete
#             customer.role = "inactive"
#             self.db.commit()
#             self.db.refresh(customer)

#         return customer

#     # ==========================================================
#     # ACCOUNT MANAGEMENT
#     # ==========================================================

#     def create_account(
#         self,
#         customer_id,
#         account_number,
#         account_type,
#         balance=0,
#         currency="LKR"
#     ):
#         account = Account(
#             customer_id=customer_id,
#             account_number=account_number,
#             account_type=account_type,
#             balance=balance,
#             currency=currency,
#             status="ACTIVE"
#         )

#         self.db.add(account)
#         self.db.commit()
#         self.db.refresh(account)

#         return account

#     def get_account(self, account_number):
#         return (
#             self.db.query(Account)
#             .filter(Account.account_number == account_number)
#             .first()
#         )

#     def get_customer_accounts(self, customer_id):
#         return (
#             self.db.query(Account)
#             .filter(Account.customer_id == customer_id)
#             .all()
#         )

#     def get_all_accounts(self):
#         return self.db.query(Account).all()

#     def block_account(self, account_number):
#         account = self.get_account(account_number)

#         if account:
#             account.status = "BLOCKED"
#             self.db.commit()
#             self.db.refresh(account)

#         return account

#     def activate_account(self, account_number):
#         account = self.get_account(account_number)

#         if account:
#             account.status = "ACTIVE"
#             self.db.commit()
#             self.db.refresh(account)

#         return account

#     def update_balance(self, account_number, amount):
#         account = self.get_account(account_number)

#         if not account:
#             return None

#         amount = Decimal(str(amount))
#         account.balance += amount

#         self.db.commit()
#         self.db.refresh(account)

#         return account.balance

#     # ==========================================================
#     # TRANSACTION MANAGEMENT
#     # ==========================================================

#     def save_transaction(self, transaction):
#         obj = Transaction(
#             transaction_id=transaction.get("transaction_id"),
#             sender_account=transaction.get("sender_account"),
#             receiver_account=transaction.get("receiver_account"),
#             receiver_bank=transaction.get("receiver_bank"),
#             amount=transaction.get("amount"),
#             currency=transaction.get("currency", "LKR"),
#             transaction_type=transaction.get("transaction_type"),
#             country=transaction.get("country", "SRI_LANKA"),
#             transaction_count=transaction.get("transaction_count", 0),
#             status=transaction.get("status", "SUCCESS"),
#             transaction_hash=transaction.get("transaction_hash"),
#             transaction_time=transaction.get(
#                 "transaction_time",
#                 datetime.now()
#             )
#         )

#         self.db.add(obj)
#         self.db.commit()
#         self.db.refresh(obj)

#         return obj

#     def get_transaction_by_id(self, transaction_id):
#         return (
#             self.db.query(Transaction)
#             .filter(Transaction.transaction_id == transaction_id)
#             .first()
#         )

#     def get_all_transactions(self):
#         return self.db.query(Transaction).all()

#     # ==========================================================
#     # ADMIN TRANSACTION CRUD
#     # ==========================================================

#     def update_transaction(
#         self,
#         transaction_id,
#         status=None,
#         amount=None
#     ):
#         transaction = (
#             self.db.query(Transaction)
#             .filter(Transaction.id == transaction_id)
#             .first()
#         )

#         if transaction:
#             if status:
#                 transaction.status = status

#             if amount:
#                 transaction.amount = amount

#             self.db.commit()
#             self.db.refresh(transaction)

#         return transaction

#     def delete_transaction(self, transaction_id):
#         transaction = (
#             self.db.query(Transaction)
#             .filter(Transaction.id == transaction_id)
#             .first()
#         )

#         if transaction:
#             transaction.status = "DELETED"
#             self.db.commit()
#             self.db.refresh(transaction)

#         return transaction

#     # ==========================================================
#     # FRAUD MANAGEMENT
#     # ==========================================================

#     def save_fraud_log(
#         self,
#         transaction,
#         fraud_result
#     ):
#         transaction_obj = self.save_transaction(transaction)

#         alert = FraudAlert(
#             transaction_id=transaction_obj.id,
#             risk_score=fraud_result.get("risk_score", 0),
#             risk_level=fraud_result.get("risk_level", "HIGH"),
#             reason=str(fraud_result.get("rule_matches", "Fraud detected")),
#             action_taken="BLOCKED",
#             created_at=datetime.now()
#         )

#         self.db.add(alert)
#         self.db.commit()
#         self.db.refresh(alert)

#         return alert

#     def get_fraud_alerts(self):
#         return self.db.query(FraudAlert).all()

#     # ==========================================================
#     # ADMIN FRAUD CRUD
#     # ==========================================================

#     def get_fraud_alert_by_id(self, alert_id):
#         return (
#             self.db.query(FraudAlert)
#             .filter(FraudAlert.id == alert_id)
#             .first()
#         )

#     def update_fraud_alert(
#         self,
#         alert_id,
#         risk_score=None,
#         risk_level=None,
#         action_taken=None
#     ):
#         alert = self.get_fraud_alert_by_id(alert_id)

#         if alert:
#             if risk_score is not None:
#                 alert.risk_score = risk_score

#             if risk_level:
#                 alert.risk_level = risk_level

#             if action_taken:
#                 alert.action_taken = action_taken

#             self.db.commit()
#             self.db.refresh(alert)

#         return alert

#     def delete_fraud_alert(self, alert_id):
#         alert = self.get_fraud_alert_by_id(alert_id)

#         if alert:
#             self.db.delete(alert)
#             self.db.commit()

#         return alert

#     # ==========================================================
#     # ADMIN FRAUD ALERT CREATE
#     # ==========================================================

#     def create_fraud_alert(
#         self,
#         transaction_id,
#         risk_score,
#         risk_level,
#         reason,
#         action_taken
#     ):
#         alert = FraudAlert(
#             transaction_id=transaction_id,
#             risk_score=risk_score,
#             risk_level=risk_level,
#             reason=reason,
#             action_taken=action_taken,
#             created_at=datetime.now()
#         )

#         self.db.add(alert)
#         self.db.commit()
#         self.db.refresh(alert)

#         return alert

#     # ==========================================================
#     # TRANSACTION DATABASE ID SEARCH
#     # ==========================================================

#     def get_transaction_by_database_id(
#         self,
#         transaction_id
#     ):
#         return (
#             self.db.query(Transaction)
#             .filter(Transaction.id == transaction_id)
#             .first()
#         )

#     # ==========================================================
#     # ADMIN TRANSACTION FULL UPDATE
#     # ==========================================================

#     def update_transaction_full(
#         self,
#         transaction_id,
#         data
#     ):
#         transaction = self.get_transaction_by_database_id(
#             transaction_id
#         )

#         if transaction:
#             if "sender_account" in data:
#                 transaction.sender_account = data["sender_account"]

#             if "receiver_account" in data:
#                 transaction.receiver_account = data["receiver_account"]

#             if "amount" in data:
#                 transaction.amount = data["amount"]

#             if "status" in data:
#                 transaction.status = data["status"]

#             if "transaction_type" in data:
#                 transaction.transaction_type = data["transaction_type"]

#             self.db.commit()
#             self.db.refresh(transaction)

#         return transaction

#     # ==========================================================
#     # EXTERNAL TRANSFERS
#     # ==========================================================

#     def save_external_transfer(self, transfer_data):
#         transfer = ExternalTransfer(
#             transaction_id=transfer_data.get("transaction_id"),
#             bank_code=transfer_data.get("bank_code"),
#             receiver_account=transfer_data.get("receiver_account"),
#             digital_signature=transfer_data.get("digital_signature"),
#             certificate=transfer_data.get("certificate"),
#             status=transfer_data.get("status", "PENDING"),
#             transfer_time=transfer_data.get(
#                 "transfer_time",
#                 datetime.utcnow()
#             )
#         )

#         self.db.add(transfer)
#         self.db.commit()
#         self.db.refresh(transfer)

#         return transfer

#     # ==========================================================
#     # LOGIN HISTORY
#     # ==========================================================

#     def save_login_history(
#         self,
#         customer_id,
#         ip_address,
#         status
#     ):
#         login = LoginHistory(
#             customer_id=customer_id,
#             ip_address=ip_address,
#             status=status,
#             login_time=datetime.now()
#         )

#         self.db.add(login)
#         self.db.commit()
#         self.db.refresh(login)

#         return login

#     def get_login_history(self, limit=100):
#         return (
#             self.db.query(LoginHistory)
#             .order_by(LoginHistory.login_time.desc())
#             .limit(limit)
#             .all()
#         )

#     # ==========================================================
#     # AUDIT LOGGING
#     # ==========================================================

#     def create_audit_log(
#         self,
#         action,
#         username
#     ):
#         log = AuditLog(
#             action=action,
#             username=username,
#             log_time=datetime.now()
#         )

#         self.db.add(log)
#         self.db.commit()
#         self.db.refresh(log)

#         return log

#     def get_audit_logs(self, limit=100):
#         return (
#             self.db.query(AuditLog)
#             .order_by(AuditLog.log_time.desc())
#             .limit(limit)
#             .all()
#         )

# from datetime import datetime
# from sqlalchemy.orm import Session
# from decimal import Decimal
# from .models import (
#     Customer,
#     Account,
#     Transaction,
#     FraudAlert,
#     ExternalTransfer,
#     LoginHistory,
#     AuditLog
# )


# class DatabaseService:

#     def __init__(self, db: Session):
#         self.db = db

#     # ==========================================================
#     # CUSTOMER MANAGEMENT
#     # customers table
#     # ==========================================================

#     def create_customer(self, username, email, password_hash, phone=None, role="customer"):
#         customer = Customer(
#             username=username,
#             email=email,
#             password_hash=password_hash,
#             phone=phone,
#             role=role,
#             created_at=datetime.now()
#         )
#         self.db.add(customer)
#         self.db.commit()
#         self.db.refresh(customer)
#         return customer

#     def get_customer_by_id(self, customer_id):
#         return self.db.query(Customer).filter(Customer.id == customer_id).first()

#     def get_customer_by_username(self, username):
#         return self.db.query(Customer).filter(Customer.username == username).first()

#     def get_customer_by_email(self, email):
#         return self.db.query(Customer).filter(Customer.email == email).first()

#     def username_exists(self, username):
#         return self.db.query(Customer).filter(Customer.username == username).first() is not None

#     def email_exists(self, email):
#         return self.db.query(Customer).filter(Customer.email == email).first() is not None

#     def update_customer_profile(self, customer_id, phone=None, role=None):
#         customer = self.get_customer_by_id(customer_id)
#         if customer:
#             if phone:
#                 customer.phone = phone
#             if role:
#                 customer.role = role
#             self.db.commit()
#         return customer

#     def get_all_customers(self):
#         return self.db.query(Customer).all()

#     def deactivate_customer(self, customer_id):
#         customer = self.get_customer_by_id(customer_id)
#         if customer:
#             customer.role = "inactive"
#             self.db.commit()
#         return customer

#     # ==========================================================
#     # ACCOUNT MANAGEMENT
#     # ==========================================================

#     def create_account(self, customer_id, account_number, account_type, balance=0, currency="LKR"):
#         account = Account(
#             customer_id=customer_id,
#             account_number=account_number,
#             account_type=account_type,
#             balance=balance,
#             currency=currency,
#             status="ACTIVE"
#         )
#         self.db.add(account)
#         self.db.commit()
#         self.db.refresh(account)
#         return account

#     def get_account(self, account_number):
#         return self.db.query(Account).filter(Account.account_number == account_number).first()

#     def get_customer_accounts(self, customer_id):
#         return self.db.query(Account).filter(Account.customer_id == customer_id).all()

#     def get_account_status(self, account_number):
#         account = self.get_account(account_number)
#         return account.status if account else None

#     def get_balance(self, account_number):
#         account = self.get_account(account_number)
#         return account.balance if account else 0

#     def update_balance(self, account_number, amount):
#         account = self.get_account(account_number)
#         if not account:
#             return None
#         amount = Decimal(str(amount))
#         account.balance += amount
#         self.db.commit()
#         self.db.refresh(account)
#         return account.balance

#     # ==========================================================
#     # TRANSACTION MANAGEMENT
#     # ==========================================================

#     def save_transaction(self, transaction):
#         obj = Transaction(
#             transaction_id=transaction.get("transaction_id"),
#             sender_account=transaction.get("sender_account"),
#             receiver_account=transaction.get("receiver_account"),
#             receiver_bank=transaction.get("receiver_bank"),
#             amount=transaction.get("amount"),
#             currency=transaction.get("currency", "LKR"),
#             transaction_type=transaction.get("transaction_type"),
#             country=transaction.get("country", "SRI_LANKA"),
#             transaction_count=transaction.get("transaction_count", 0),
#             status=transaction.get("status", "SUCCESS"),
#             transaction_hash=transaction.get("transaction_hash"),
#             transaction_time=transaction.get("transaction_time", datetime.now())
#         )
#         self.db.add(obj)
#         self.db.commit()
#         self.db.refresh(obj)
#         return obj

#     def get_transaction_by_id(self, transaction_id):
#         return self.db.query(Transaction).filter(Transaction.transaction_id == transaction_id).first()

#     def get_transaction_database_id(self, transaction_id):
#         transaction = self.get_transaction_by_id(transaction_id)
#         return transaction.id if transaction else None

#     def get_all_transactions(self):
#         return self.db.query(Transaction).all()

#     # ==========================================================
#     # FRAUD MANAGEMENT
#     # ==========================================================

#     def save_fraud_log(self, transaction, fraud_result):
#         transaction_obj = self.save_transaction(transaction)
#         alert = FraudAlert(
#             transaction_id=transaction_obj.id,
#             risk_score=fraud_result.get("risk_score", 0),
#             risk_level=fraud_result.get("risk_level", "HIGH"),
#             reason=str(fraud_result.get("rule_matches", "Fraud detected")),
#             action_taken="BLOCKED",
#             created_at=datetime.now()
#         )
#         self.db.add(alert)
#         self.db.commit()
#         self.db.refresh(alert)
#         return alert

#     def get_fraud_alerts(self):
#         return self.db.query(FraudAlert).all()

#     # ==========================================================
#     # EXTERNAL BANK TRANSFERS
#     # ==========================================================

#     def save_external_transfer(self, transfer_data):
#         transfer = ExternalTransfer(
#             transaction_id=transfer_data.get("transaction_id"),
#             bank_code=transfer_data.get("bank_code"),
#             receiver_account=transfer_data.get("receiver_account"),
#             digital_signature=transfer_data.get("digital_signature"),
#             certificate=transfer_data.get("certificate"),
#             status=transfer_data.get("status", "PENDING"),
#             transfer_time=transfer_data.get("transfer_time", datetime.utcnow()),
#         )
#         self.db.add(transfer)
#         self.db.commit()
#         self.db.refresh(transfer)
#         return transfer

#     def get_external_transfers(self):
#         return self.db.query(ExternalTransfer).all()

#     # ==========================================================
#     # LOGIN HISTORY
#     # ==========================================================

#     def save_login_history(self, customer_id, ip_address, status):
#         login = LoginHistory(
#             customer_id=customer_id,
#             ip_address=ip_address,
#             status=status,
#             login_time=datetime.now(),
#         )
#         self.db.add(login)
#         self.db.commit()
#         self.db.refresh(login)
#         return login

#     def get_login_history(self, limit=100):
#         return (
#             self.db.query(LoginHistory)
#             .order_by(LoginHistory.login_time.desc())
#             .limit(limit)
#             .all()
#         )

#     # ==========================================================
#     # AUDIT LOGGING
#     # ==========================================================

#     def create_audit_log(self, action, username):
#         log = AuditLog(
#             action=action,
#             username=username,
#             log_time=datetime.now(),
#         )
#         self.db.add(log)
#         self.db.commit()
#         self.db.refresh(log)
#         return log

#     def get_audit_logs(self, limit=100):
#         return (
#             self.db.query(AuditLog)
#             .order_by(AuditLog.log_time.desc())
#             .limit(limit)
#             .all()
#         )

#     # ==========================================================
#     # ADMIN ACCOUNT MANAGEMENT
#     # ==========================================================

#     def get_all_accounts(self):
#         return self.db.query(Account).all()

#     def block_account(self, account_number):
#         account = self.get_account(account_number)
#         if account:
#             account.status = "BLOCKED"
#             self.db.commit()
#             self.db.refresh(account)
#         return account

#     def activate_account(self, account_number):
#         account = self.get_account(account_number)
#         if account:
#             account.status = "ACTIVE"
#             self.db.commit()
#             self.db.refresh(account)
#         return account