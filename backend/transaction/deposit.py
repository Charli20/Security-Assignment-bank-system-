import uuid
from datetime import datetime

from backend.transaction.validation import TransactionValidator


class Deposit:

    def __init__(
        self,
        transaction_service,
        database,
        validator=None
    ):

        self.transaction_service = transaction_service

        self.database = database

        # Use provided validator or create one
        if validator:

            self.validator = validator

        else:

            self.validator = TransactionValidator()



    # -----------------------------------------
    # DEPOSIT MONEY
    # -----------------------------------------

    def deposit_money(
        self,
        account_number,
        amount,
        currency="LKR"
    ):


        account_check = (
            self.validator
            .validate_account_number(
                account_number
            )
        )


        if not account_check["valid"]:

            return {

                "status": "FAILED",

                "reason":
                account_check["message"]

            }



        amount_check = (
            self.validator
            .validate_amount(
                amount
            )
        )


        if not amount_check["valid"]:

            return {

                "status": "FAILED",

                "reason":
                amount_check["message"]

            }



        # -----------------------------------------
        # CREATE TRANSACTION DATA
        # -----------------------------------------

        transaction = {


            "transaction_id":

            str(uuid.uuid4()),



            "sender_account":

            None,



            "receiver_account":

            account_number,



            "receiver_bank":

            "INTERNAL_BANK",



            "amount":

            amount,



            "currency":

            currency,



            "transaction_type":

            "DEPOSIT",



            "country":

            "SRI_LANKA",



            "transaction_count":

            1,



            "transaction_hash":

            None,



            "digital_signature":

            None,



            "transaction_time":

            datetime.utcnow()

        }



        # -----------------------------------------
        # PROCESS TRANSACTION
        # TransactionService will add signature
        # -----------------------------------------

        result = (

            self.transaction_service

            .process_transaction(

                transaction

            )

        )



        # -----------------------------------------
        # UPDATE ACCOUNT BALANCE
        # -----------------------------------------

        if result["status"] == "SUCCESS":


            self.database.update_balance(

                account_number,

                amount

            )



        return result