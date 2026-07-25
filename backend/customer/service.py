from backend.database.database_service import DatabaseService


class CustomerService:


    def __init__(
        self,
        db
    ):

        self.database = DatabaseService(db)



    # ==========================================
    # GET CUSTOMER PROFILE
    # ==========================================

    def get_profile(
        self,
        customer_id
    ):

        customer = (
            self.database
            .get_customer_by_id(
                customer_id
            )
        )


        if not customer:

            return {

                "status":"FAILED",

                "message":
                "Customer not found"

            }


        return {


            "status":"SUCCESS",

            "customer":{

                "id":
                customer.id,

                "username":
                customer.username,

                "email":
                customer.email,

                "phone":
                customer.phone,

                "role":
                customer.role,

                "created_at":
                customer.created_at,

                "balance":
                self.database.get_customer_balance(
                   customer.id)

            }

        }



    # ==========================================
    # UPDATE PROFILE
    # ==========================================

    def update_profile(
        self,
        customer_id,
        phone
    ):


        customer = (
            self.database
            .update_customer_profile(
                customer_id,
                phone
            )
        )


        if not customer:


            return {


                "status":
                "FAILED",

                "message":
                "Customer not found"

            }



        return {


            "status":
            "SUCCESS",

            "message":
            "Profile updated"

        }




    # ==========================================
    # CUSTOMER ACCOUNTS
    # ==========================================

    def get_accounts(
        self,
        customer_id
    ):


        accounts = (
            self.database
            .get_customer_accounts(
                customer_id
            )
        )


        result=[]


        for account in accounts:


            result.append(

                {

                "id":
                account.id,

                "account_number":
                account.account_number,


                "account_type":
                account.account_type,


                "balance":
                float(account.balance),


                "currency":
                account.currency,


                "status":
                account.status

                }

            )



        return {


            "status":
            "SUCCESS",

            "accounts":
            result

        }




    # ==========================================
    # TRANSACTION HISTORY
    # ==========================================

    def get_transactions(
        self,
        customer_id
    ):


        accounts = (
            self.database
            .get_customer_accounts(
                customer_id
            )
        )


        account_numbers = [

            acc.account_number

            for acc in accounts

        ]


        transactions = (
            self.database
            .get_all_transactions()
        )


        result=[]



        for transaction in transactions:


            if (

                transaction.sender_account
                in account_numbers

                or

                transaction.receiver_account
                in account_numbers

            ):


                result.append(

                    {


                    "transaction_id":
                    transaction.transaction_id,


                    "type":
                    transaction.transaction_type,


                    "amount":
                    float(transaction.amount),


                    "currency":
                    transaction.currency,


                    "status":
                    transaction.status,


                    "time":
                    transaction.transaction_time


                    }

                )



        return {


            "status":
            "SUCCESS",

            "transactions":
            result

        }