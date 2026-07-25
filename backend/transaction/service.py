from backend.transaction.deposit import Deposit
from backend.transaction.withdrawal import Withdrawal
from backend.transaction.transfer import Transfer

from backend.transaction.transaction_service import TransactionService
from backend.transaction.validation import TransactionValidator

from backend.fraud_detection.fraud_engine import FraudEngine



class TransactionController:


    def __init__(
        self,
        database
    ):

        self.database = database


        # ------------------------------
        # Fraud Detection Engine
        # ------------------------------

        fraud_engine = FraudEngine()



        # ------------------------------
        # Transaction Processor
        # ------------------------------

        self.transaction_service = TransactionService(

            database,

            fraud_engine

        )



        # ------------------------------
        # Validator
        # ------------------------------

        validator = TransactionValidator()



        # ------------------------------
        # Deposit Service
        # ------------------------------

        self.deposit_service = Deposit(

            self.transaction_service,

            database,

            validator

        )



        # ------------------------------
        # Withdrawal Service
        # ------------------------------

        self.withdraw_service = Withdrawal(

            self.transaction_service,

            database,

            validator

        )



        # ------------------------------
        # Transfer Service
        # ------------------------------

        self.transfer_service = Transfer(

            self.transaction_service,

            database

        )




    # ==============================
    # Deposit
    # ==============================


    def deposit(
        self,
        account_number,
        amount,
        currency
    ):


        return self.deposit_service.deposit_money(

            account_number,

            amount,

            currency

        )




    # ==============================
    # Withdrawal
    # ==============================


    def withdraw(
        self,
        account_number,
        amount,
        currency
    ):


        return self.withdraw_service.withdraw_money(

            account_number,

            amount,

            currency

        )




    # ==============================
    # Internal Transfer
    # ==============================


    def transfer(

        self,

        sender_account,

        receiver_account,

        amount,

        currency

    ):


        return self.transfer_service.internal_transfer(

            sender_account,

            receiver_account,

            amount,

            currency

        )




    # ==============================
    # External Transfer
    # ==============================


    def external_transfer(

        self,

        sender_account,

        bank_code,

        receiver_account,

        amount,

        currency

    ):


        return self.transfer_service.external_transfer(

            sender_account,

            bank_code,

            receiver_account,

            amount,

            currency

        )




    # ==============================
    # Transaction History
    # ==============================


    def history(self):

        return self.database.get_all_transactions()