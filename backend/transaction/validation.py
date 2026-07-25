from decimal import Decimal


class TransactionValidator:


    MIN_AMOUNT = Decimal("1")

    MAX_AMOUNT = Decimal("1000000")


    ALLOWED_CURRENCIES = [

        "LKR",
        "USD",
        "EUR",
        "GBP",
        "JPY"

    ]


    ALLOWED_TRANSACTION_TYPES = [

        "DEPOSIT",

        "WITHDRAWAL",

        "TRANSFER",

        "EXTERNAL_TRANSFER"

    ]



    MAX_TRANSACTION_PER_MINUTE = 5



    # ==================================================
    # AMOUNT VALIDATION
    # ==================================================

    @staticmethod
    def validate_amount(amount):

        if amount is None:

            return {

                "valid": False,

                "message":
                "Amount is required"

            }



        try:

            amount = Decimal(
                str(amount)
            )

        except Exception:


            return {

                "valid": False,

                "message":
                "Invalid amount format"

            }




        if amount < TransactionValidator.MIN_AMOUNT:


            return {

                "valid": False,

                "message":
                "Minimum amount is 1"

            }




        if amount > TransactionValidator.MAX_AMOUNT:


            return {

                "valid": False,

                "message":
                "Transaction limit exceeded"

            }




        return {

            "valid": True,

            "message":
            "Valid amount"

        }




    # ==================================================
    # ACCOUNT NUMBER VALIDATION
    # ==================================================

    @staticmethod
    def validate_account_number(account_number):


        if not account_number:


            return {

                "valid": False,

                "message":
                "Account number required"

            }



        account_number = str(
            account_number
        )



        if not account_number.isdigit():


            return {

                "valid": False,

                "message":
                "Account number must contain numbers only"

            }



        if len(account_number) < 8:


            return {

                "valid": False,

                "message":
                "Invalid account number length"

            }



        return {


            "valid": True,

            "message":
            "Valid account number"

        }




    # ==================================================
    # CURRENCY VALIDATION
    # ==================================================

    @staticmethod
    def validate_currency(currency):


        if not currency:


            return {

                "valid":False,

                "message":
                "Currency required"

            }




        if currency not in TransactionValidator.ALLOWED_CURRENCIES:


            return {

                "valid":False,

                "message":
                "Unsupported currency"

            }



        return {


            "valid":True,

            "message":
            "Currency accepted"

        }




    # ==================================================
    # TRANSACTION TYPE VALIDATION
    # ==================================================

    @staticmethod
    def validate_transaction_type(transaction_type):


        if not transaction_type:


            return {


                "valid":False,

                "message":
                "Transaction type required"

            }



        if transaction_type not in TransactionValidator.ALLOWED_TRANSACTION_TYPES:


            return {


                "valid":False,

                "message":
                "Invalid transaction type"

            }



        return {


            "valid":True,

            "message":
            "Valid transaction type"

        }




    # ==================================================
    # BALANCE VALIDATION
    # ==================================================

    @staticmethod
    def validate_balance(balance, amount):


        if balance is None:


            return {


                "valid":False,

                "message":
                "Account balance not found"

            }




        if Decimal(str(balance)) < Decimal(str(amount)):


            return {


                "valid":False,

                "message":
                "Insufficient balance"

            }



        return {


            "valid":True,

            "message":
            "Balance available"

        }




    # ==================================================
    # TRANSFER VALIDATION
    # ==================================================

    @staticmethod
    def validate_transfer(
        sender_account,
        receiver_account
    ):


        if sender_account == receiver_account:


            return {


                "valid":False,

                "message":
                "Cannot transfer to same account"

            }



        return {


            "valid":True,

            "message":
            "Transfer accounts valid"

        }