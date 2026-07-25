import uuid
from datetime import datetime


class Transfer:

    def __init__(
        self,
        transaction_service,
        database,
        swift_gateway=None
    ):

        self.transaction_service = transaction_service
        self.database = database
        self.swift_gateway = swift_gateway


    # -----------------------------------------
    # INTERNAL TRANSFER
    # -----------------------------------------

    def internal_transfer(
        self,
        sender_account,
        receiver_account,
        amount,
        currency="LKR"
    ):

        balance = (
            self.database
            .get_balance(
                sender_account
            )
        )


        if balance < amount:

            return {

                "status": "FAILED",
                "reason": "Insufficient funds"

            }



        transaction = {


            "transaction_id":
            str(uuid.uuid4()),


            "sender_account":
            sender_account,


            "receiver_account":
            receiver_account,


            "receiver_bank":
            "INTERNAL_BANK",


            "amount":
            amount,


            "currency":
            currency,


            "transaction_type":
            "TRANSFER",


            "country":
            "SRI_LANKA",


            "transaction_count":
            1,


            "transaction_hash":
            None,


            "transaction_time":
            datetime.now()

        }



        result = (
            self.transaction_service
            .process_transaction(
                transaction
            )
        )



        if result["status"] == "SUCCESS":


            self.database.update_balance(
                sender_account,
                -amount
            )


            self.database.update_balance(
                receiver_account,
                amount
            )



        return result




    # -----------------------------------------
    # EXTERNAL BANK TRANSFER
    # -----------------------------------------

    def external_transfer(
        self,
        sender_account,
        bank_code,
        receiver_account,
        amount,
        currency="LKR"
    ):


        balance = (
            self.database
            .get_balance(
                sender_account
            )
        )


        if balance < amount:

            return {

                "status": "FAILED",
                "reason": "Insufficient funds"

            }



        transaction = {


            "transaction_id":
            str(uuid.uuid4()),


            "sender_account":
            sender_account,


            "receiver_account":
            receiver_account,


            "receiver_bank":
            bank_code,


            "amount":
            amount,


            "currency":
            currency,


            "transaction_type":
            "EXTERNAL_TRANSFER",


            "country":
            "INTERNATIONAL",


            "transaction_count":
            1,


            "transaction_hash":
            None,


            "transaction_time":
            datetime.now()

        }



        print("EXTERNAL TRANSFER DATA")
        print(transaction)



        result = (
            self.transaction_service
            .process_transaction(
                transaction
            )
        )



        if result["status"] != "SUCCESS":

            return result




        # Deduct sender balance

        self.database.update_balance(
            sender_account,
            -amount
        )



        # Save external transfer

        self.database.save_external_transfer(
         {
           "transaction_id": result["transaction_id"],   # ✅ database ID
            "bank_code": bank_code,
            "receiver_account": receiver_account,
            "status": "SUCCESS",
            "transfer_time": datetime.now()
         }
)



        # Optional SWIFT gateway

        if self.swift_gateway:


            return (
                self.swift_gateway
                .send_payment(
                    transaction
                )
            )



        return result

# import uuid
# from datetime import datetime



# class Transfer:



#     def __init__(
#         self,
#         transaction_service,
#         database,
#         swift_gateway=None
#     ):

#         self.transaction_service = transaction_service
#         self.database = database
#         self.swift_gateway = swift_gateway




#     # -----------------------------------------
#     # INTERNAL TRANSFER
#     # -----------------------------------------

#     def internal_transfer(
#         self,
#         sender_account,
#         receiver_account,
#         amount,
#         currency="LKR"
#     ):


#         balance = (
#             self.database
#             .get_balance(
#                 sender_account
#             )
#         )


#         if balance < amount:


#             return {

#                 "status":"FAILED",
#                 "reason":
#                 "Insufficient funds"

#             }




#         transaction = {


#             "transaction_id":
#             str(uuid.uuid4()),



#             "sender_account":
#             sender_account,



#             "receiver_account":
#             receiver_account,



#             "receiver_bank":
#             "INTERNAL_BANK",



#             "amount":
#             amount,



#             "currency":
#             currency,



#             "transaction_type":
#             "TRANSFER",



#             "country":
#             "SRI_LANKA",



#             "transaction_count":
#             1,



#             "transaction_hash":
#             None,



#             "transaction_time":
#             datetime.now()

#         }




#         result = (
#             self.transaction_service
#             .process_transaction(
#                 transaction
#             )
#         )



#         if result["status"]=="SUCCESS":


#             self.database.update_balance(
#                 sender_account,
#                 -amount
#             )


#             self.database.update_balance(
#                 receiver_account,
#                 amount
#             )



#         return result




#     # -----------------------------------------
#     # EXTERNAL BANK TRANSFER
#     # -----------------------------------------

# def external_transfer(
#     self,
#     sender_account,
#     bank_code,
#     receiver_account,
#     amount,
#     currency="LKR"
# ):


#     balance = (
#         self.database
#         .get_balance(
#             sender_account
#         )
#     )


#     if balance < amount:

#         return {

#             "status":"FAILED",

#             "reason":
#             "Insufficient funds"

#         }



#     transaction = {


#         "transaction_id":
#         str(uuid.uuid4()),


#         "sender_account":
#         sender_account,


#         "receiver_account":
#         receiver_account,


#         "receiver_bank":
#         bank_code,


#         "amount":
#         amount,


#         "currency":
#         currency,


#         "transaction_type":
#         "EXTERNAL_TRANSFER",


#         "country":
#         "INTERNATIONAL",


#         "transaction_count":
#         1,


#         "transaction_hash":
#         None,


#         "transaction_time":
#         datetime.now()

#     }

#     print("EXTERNAL TRANSFER DATA")
#     print(transaction)



#     result = (
#         self.transaction_service
#         .process_transaction(
#             transaction
#         )
#     )



#     if result["status"] != "SUCCESS":

#         return result



#     # deduct money from customer account

#     self.database.update_balance(
#         sender_account,
#         -amount
#     )



#     # save external transfer record

#     self.database.save_external_transfer(

#         {

#             "transaction_id":
#             transaction["transaction_id"],


#             "bank_code":
#             bank_code,


#             "receiver_account":
#             receiver_account,


#             "status":
#             "SUCCESS",


#             "transfer_time":
#             datetime.now()

#         }

#     )



#     if self.swift_gateway:


#         return (
#             self.swift_gateway
#             .send_payment(
#                 transaction
#             )
#         )



#     return result