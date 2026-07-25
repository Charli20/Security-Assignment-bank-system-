from fastapi import APIRouter, Depends
from datetime import datetime

from backend.database.connection import SessionLocal
from backend.database.database_service import DatabaseService
from backend.database.models import Account
from backend.transaction.service import TransactionController
from backend.authentication.auth_service import verify_token


router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"],
)


def get_controller():
    db = SessionLocal()
    database = DatabaseService(db)
    return TransactionController(database), db


def _log_transaction_audit(db, username, action, detail):
    database = DatabaseService(db)
    database.create_audit_log(f"{action}: {detail}", username)


def _serialize_transaction(transaction):
    return {
        "id": transaction.id,
        "transaction_id": transaction.transaction_id,
        "type": transaction.transaction_type,
        "amount": float(transaction.amount),
        "currency": transaction.currency,
        "status": transaction.status,
        "sender_account": transaction.sender_account,
        "receiver_account": transaction.receiver_account,
        "receiver_bank": transaction.receiver_bank,
        "transaction_time": transaction.transaction_time.isoformat() if transaction.transaction_time else None,
    }


def _filter_transactions_for_customer(transactions, account_numbers):
    account_numbers = {str(account_number) for account_number in account_numbers}

    filtered = []
    for transaction in transactions:
        sender_account = str(transaction.sender_account) if transaction.sender_account is not None else None
        receiver_account = str(transaction.receiver_account) if transaction.receiver_account is not None else None

        if sender_account in account_numbers or receiver_account in account_numbers:
            filtered.append(_serialize_transaction(transaction))

    return filtered




# =====================================
# Deposit
# =====================================


# @router.post("/deposit")
# def deposit(
#     account_number: str,
#     amount: float,
#     currency: str = "LKR",
#     user=Depends(verify_token),
# ):
#     controller, db = get_controller()
#     try:
#         result = controller.deposit(account_number, amount, currency)
#         if result.get("status") == "SUCCESS":
#             _log_transaction_audit(db, user["sub"], "DEPOSIT", f"{account_number} {amount} {currency}")
#         return result
#     finally:
#         db.close()
@router.post("/deposit")
def deposit(
    account_number: str,
    amount: float,
    currency: str = "LKR",
    user=Depends(verify_token),
):

    controller, db = get_controller()

    try:

        transaction_data = {
            "sender_account": None,
            "receiver_account": account_number,
            "amount": amount,
            "currency": currency,
            "transaction_type": "DEPOSIT",
            "country": "SRI_LANKA",
            "transaction_count": 1
        }


        fraud_result = fraud_engine.check_transaction(
            transaction_data
        )


        if fraud_result["blocked"]:

            return {
                "status": "FAILED",
                "message": "Deposit blocked due to fraud detection",
                "fraud_result": fraud_result
            }


        result = controller.deposit(
            account_number,
            amount,
            currency
        )


        if result.get("status") == "SUCCESS":

            _log_transaction_audit(
                db,
                user["sub"],
                "DEPOSIT",
                f"{account_number} {amount} {currency}"
            )


        return result


    finally:
        db.close()

# @router.post("/withdraw")
# def withdraw(
#     account_number: str,
#     amount: float,
#     currency: str = "LKR",
#     user=Depends(verify_token),
# ):
#     controller, db = get_controller()
#     try:
#         result = controller.withdraw(account_number, amount, currency)
#         if result.get("status") == "SUCCESS":
#             _log_transaction_audit(db, user["sub"], "WITHDRAW", f"{account_number} {amount} {currency}")
#         return result
#     finally:
#         db.close()
@router.post("/withdraw")
def withdraw(
    account_number: str,
    amount: float,
    currency: str = "LKR",
    user=Depends(verify_token),
):

    controller, db = get_controller()

    try:

        transaction_data = {
            "sender_account": account_number,
            "receiver_account": None,
            "amount": amount,
            "currency": currency,
            "transaction_type": "WITHDRAW",
            "country": "SRI_LANKA",
            "transaction_count": 1
        }


        fraud_result = fraud_engine.check_transaction(
            transaction_data
        )


        if fraud_result["blocked"]:

            return {
                "status": "FAILED",
                "message": "Withdrawal blocked due to fraud detection",
                "fraud_result": fraud_result
            }


        result = controller.withdraw(
            account_number,
            amount,
            currency
        )


        if result.get("status") == "SUCCESS":

            _log_transaction_audit(
                db,
                user["sub"],
                "WITHDRAW",
                f"{account_number} {amount} {currency}"
            )


        return result


    finally:
        db.close()

# =====================================
# Transfer
# =====================================

@router.post("/transfer")
def transfer(
    sender_account: str,
    receiver_account: str,
    amount: float,
    transfer_type: str = "INTERNAL_BANK",
    bank_code: str = None,
    currency: str = "LKR",
    user=Depends(verify_token),
):

    controller, db = get_controller()
    print("TRANSFER TYPE:", transfer_type)
    print("BANK CODE:",bank_code)
    try:

        # ===============================
        # INTERNAL BANK TRANSFER
        # ===============================

        if transfer_type == "INTERNAL_BANK":

            result = controller.transfer(
                sender_account,
                receiver_account,
                amount,
                currency
            )


        # ===============================
        # EXTERNAL BANK TRANSFER
        # ===============================

        elif transfer_type == "EXTERNAL_BANK":

            if not bank_code:
                return {
                    "status": "FAILED",
                    "reason": "External bank name is required"
                }


            result = controller.external_transfer(
                sender_account,
                bank_code,
                receiver_account,
                amount,
                currency
            )


        else:

            return {
                "status": "FAILED",
                "reason": "Invalid transfer type"
            }



        if result.get("status") == "SUCCESS":

            _log_transaction_audit(
                db,
                user["sub"],
                transfer_type,
                f"{sender_account} -> {bank_code or receiver_account} {amount} {currency}",
            )


        return result


    finally:
        db.close()


# @router.post("/external-transfer")
# def external_transfer(
#     sender_account: str,
#     bank_code: str,
#     receiver_account: str,
#     amount: float,
#     currency: str = "LKR",
#     user=Depends(verify_token),
# ):
#     controller, db = get_controller()
#     try:
#         result = controller.external_transfer(
#             sender_account, bank_code, receiver_account, amount, currency
#         )
#         if result.get("status") == "SUCCESS":
#             _log_transaction_audit(
#                 db,
#                 user["sub"],
#                 "EXTERNAL_TRANSFER",
#                 f"{sender_account} -> {bank_code}/{receiver_account} {amount} {currency}",
#             )
#         return result
#     finally:
#         db.close()





# =====================================
# History
# =====================================


@router.get("/history")
def transaction_history(user=Depends(verify_token)):
    controller, db = get_controller()
    try:
        customer_accounts = db.query(Account).filter(Account.customer_id == user["customer_id"]).all()
        account_numbers = [account.account_number for account in customer_accounts]
        transactions = controller.history()
        return _filter_transactions_for_customer(transactions, account_numbers)
    finally:
        db.close()