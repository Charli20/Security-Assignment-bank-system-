import uuid
from datetime import datetime
from decimal import Decimal

from backend.transaction.validation import TransactionValidator


class Withdrawal:


    def __init__(
        self,
        transaction_service,
        database,
        validator=None
    ):

        self.transaction_service = transaction_service

        self.database = database


        # Create validator if not provided
        if validator:

            self.validator = validator

        else:

            self.validator = TransactionValidator()



    # -----------------------------------------
    # WITHDRAW MONEY
    # -----------------------------------------

    def withdraw_money(
        self,
        account_number,
        amount,
        currency="LKR"
    ):


        # Convert amount for banking precision

        amount = Decimal(
            str(amount)
        )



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



        balance = (
            self.database
            .get_balance(
                account_number
            )
        )



        balance_check = (
            self.validator
            .validate_balance(
                balance,
                amount
            )
        )



        if not balance_check["valid"]:

            return {

                "status": "FAILED",

                "reason":
                balance_check["message"]

            }




        # -----------------------------------------
        # CREATE WITHDRAW TRANSACTION
        # -----------------------------------------

        transaction = {


            "transaction_id":

            str(uuid.uuid4()),



            "sender_account":

            account_number,



            "receiver_account":

            None,



            "receiver_bank":

            "INTERNAL_BANK",



            "amount":

            amount,



            "currency":

            currency,



            "transaction_type":

            "WITHDRAWAL",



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
        # -----------------------------------------

        result = (

            self.transaction_service

            .process_transaction(

                transaction

            )

        )



        # -----------------------------------------
        # UPDATE BALANCE AFTER SUCCESS
        # -----------------------------------------

        if result["status"] == "SUCCESS":


            self.database.update_balance(

                account_number,

                -amount

            )



        return result