from datetime import datetime
import uuid
import json

from backend.transaction.validation import TransactionValidator
from backend.external_bank.digital_signature import DigitalSignature


class TransactionService:


    def __init__(
        self,
        database,
        fraud_engine,
        encryption_manager=None,
        logger=None
    ):

        self.database = database
        self.fraud_engine = fraud_engine
        self.encryption_manager = encryption_manager
        self.logger = logger

        self.digital_signature = DigitalSignature()



    def process_transaction(self, transaction):

        try:


            # ---------------------------------
            # Generate UUID transaction reference
            # ---------------------------------

            if "transaction_id" not in transaction:

                transaction["transaction_id"] = str(
                    uuid.uuid4()
                )


            transaction_uuid = transaction["transaction_id"]



            # ---------------------------------
            # Validate amount
            # ---------------------------------

            amount_result = (
                TransactionValidator
                .validate_amount(
                    transaction.get("amount")
                )
            )


            if not amount_result["valid"]:

                return self.failed(
                    amount_result["message"]
                )



            # ---------------------------------
            # Validate transaction type
            # ---------------------------------

            type_result = (
                TransactionValidator
                .validate_transaction_type(
                    transaction.get(
                        "transaction_type"
                    )
                )
            )


            if not type_result["valid"]:

                return self.failed(
                    type_result["message"]
                )



            # ---------------------------------
            # Validate currency
            # ---------------------------------

            currency_result = (
                TransactionValidator
                .validate_currency(
                    transaction.get(
                        "currency"
                    )
                )
            )


            if not currency_result["valid"]:

                return self.failed(
                    currency_result["message"]
                )



            # ---------------------------------
            # Fraud Detection
            # ---------------------------------

            fraud_result = (
                self.fraud_engine
                .check_transaction(
                    transaction
                )
            )



            # ---------------------------------
            # BLOCKED TRANSACTION
            # ---------------------------------

            if fraud_result["blocked"]:


                transaction["status"] = "BLOCKED"


                transaction["transaction_time"] = datetime.now()



                if "transaction_count" not in transaction:

                    transaction["transaction_count"] = 1



                transaction_data = json.dumps({

                    "transaction_id":
                    transaction_uuid,

                    "sender_account":
                    transaction.get(
                        "sender_account"
                    ),

                    "receiver_account":
                    transaction.get(
                        "receiver_account"
                    ),

                    "amount":
                    str(
                        transaction.get(
                            "amount"
                        )
                    ),

                    "currency":
                    transaction.get(
                        "currency"
                    ),

                    "transaction_type":
                    transaction.get(
                        "transaction_type"
                    ),

                    "timestamp":
                    str(
                        transaction.get(
                            "transaction_time"
                        )
                    )

                })



                transaction["digital_signature"] = (
                    self.digital_signature
                    .generate_signature(
                        transaction_data
                    )
                )



                saved_transaction = (
                    self.database
                    .save_transaction(
                        transaction
                    )
                )



                fraud_alert = {

                    "transaction_id":
                    saved_transaction.id,

                    "risk_score":
                    fraud_result.get(
                        "risk_score",
                        0
                    ),

                    "risk_level":
                    fraud_result.get(
                        "risk_level",
                        "HIGH"
                    ),

                    "reason":
                    str(
                        fraud_result.get(
                            "rule_matches",
                            []
                        )
                    ),

                    "action_taken":
                    "BLOCKED"

                }



                self.database.save_fraud_log(
                    saved_transaction.id,
                    fraud_alert
                )



                return {

                    "status":
                    "BLOCKED",

                    # Database integer ID
                    "transaction_id":
                    saved_transaction.id,

                    # Original UUID
                    "uuid":
                    transaction_uuid,

                    "risk_level":
                    fraud_result.get(
                        "risk_level"
                    ),

                    "reason":
                    fraud_result.get(
                        "rule_matches"
                    )

                }





            # ---------------------------------
            # Encryption
            # ---------------------------------

            if self.encryption_manager:


                if transaction.get("sender_account"):

                    transaction["sender_account"] = (
                        self.encryption_manager
                        .encrypt(
                            transaction["sender_account"]
                        )
                    )


                if transaction.get("receiver_account"):

                    transaction["receiver_account"] = (
                        self.encryption_manager
                        .encrypt(
                            transaction["receiver_account"]
                        )
                    )



            # ---------------------------------
            # SUCCESS TRANSACTION
            # ---------------------------------

            transaction["status"] = "SUCCESS"


            transaction["transaction_time"] = datetime.now()



            if "transaction_count" not in transaction:

                transaction["transaction_count"] = 1




            # ---------------------------------
            # Digital Signature
            # ---------------------------------

            transaction_data = json.dumps({

                "transaction_id":
                transaction_uuid,

                "sender_account":
                transaction.get(
                    "sender_account"
                ),

                "receiver_account":
                transaction.get(
                    "receiver_account"
                ),

                "amount":
                str(
                    transaction.get(
                        "amount"
                    )
                ),

                "currency":
                transaction.get(
                    "currency"
                ),

                "transaction_type":
                transaction.get(
                    "transaction_type"
                ),

                "timestamp":
                str(
                    transaction.get(
                        "transaction_time"
                    )
                )

            })



            transaction["digital_signature"] = (
                self.digital_signature
                .generate_signature(
                    transaction_data
                )
            )



            # ---------------------------------
            # Save transaction
            # ---------------------------------

            saved_transaction = (
                self.database
                .save_transaction(
                    transaction
                )
            )



            # ---------------------------------
            # RETURN DATABASE ID
            # ---------------------------------

            return {

                "status":
                "SUCCESS",

                # Integer primary key
                # Used by external_transfers FK
                "transaction_id":
                saved_transaction.id,


                # UUID reference
                "uuid":
                transaction_uuid

            }




        except Exception as error:


            return {

                "status":
                "FAILED",

                "reason":
                str(error)

            }




    # ---------------------------------
    # FAILED RESPONSE
    # ---------------------------------

    def failed(
        self,
        message
    ):

        return {

            "status":
            "FAILED",

            "reason":
            message

        }
# from datetime import datetime
# import uuid
# import json

# from backend.transaction.validation import TransactionValidator
# from backend.external_bank.digital_signature import DigitalSignature


# class TransactionService:


#     def __init__(
#         self,
#         database,
#         fraud_engine,
#         encryption_manager=None,
#         logger=None
#     ):

#         self.database = database

#         self.fraud_engine = fraud_engine

#         self.encryption_manager = encryption_manager

#         self.logger = logger


#         # Digital signature service
#         self.digital_signature = DigitalSignature()



#     def process_transaction(self, transaction):

#         try:


#             # ---------------------------------
#             # Generate transaction ID
#             # ---------------------------------

#             if "transaction_id" not in transaction:

#                 transaction["transaction_id"] = str(
#                     uuid.uuid4()
#                 )



#             # ---------------------------------
#             # Validate amount
#             # ---------------------------------

#             amount_result = (
#                 TransactionValidator
#                 .validate_amount(
#                     transaction.get("amount")
#                 )
#             )


#             if not amount_result["valid"]:

#                 return self.failed(
#                     amount_result["message"]
#                 )



#             # ---------------------------------
#             # Validate transaction type
#             # ---------------------------------

#             type_result = (
#                 TransactionValidator
#                 .validate_transaction_type(
#                     transaction.get(
#                         "transaction_type"
#                     )
#                 )
#             )


#             if not type_result["valid"]:

#                 return self.failed(
#                     type_result["message"]
#                 )



#             # ---------------------------------
#             # Validate currency
#             # ---------------------------------

#             currency_result = (
#                 TransactionValidator
#                 .validate_currency(
#                     transaction.get(
#                         "currency"
#                     )
#                 )
#             )


#             if not currency_result["valid"]:

#                 return self.failed(
#                     currency_result["message"]
#                 )



#             # ---------------------------------
#             # Fraud Detection
#             # ---------------------------------

#             fraud_result = (
#                 self.fraud_engine
#                 .check_transaction(
#                     transaction
#                 )
#             )



#             # ---------------------------------
#             # BLOCKED TRANSACTION
#             # ---------------------------------

#             if fraud_result["blocked"]:


#                 transaction["status"] = "BLOCKED"


#                 transaction[
#                     "transaction_time"
#                 ] = datetime.now()



#                 if "transaction_count" not in transaction:

#                     transaction[
#                         "transaction_count"
#                     ] = 1



#                 # Digital signature for blocked transaction

#                 transaction_data = json.dumps({

#                     "transaction_id":
#                     transaction.get(
#                         "transaction_id"
#                     ),

#                     "sender_account":
#                     transaction.get(
#                         "sender_account"
#                     ),

#                     "receiver_account":
#                     transaction.get(
#                         "receiver_account"
#                     ),

#                     "amount":
#                     str(
#                         transaction.get(
#                             "amount"
#                         )
#                     ),

#                     "currency":
#                     transaction.get(
#                         "currency"
#                     ),

#                     "transaction_type":
#                     transaction.get(
#                         "transaction_type"
#                     ),

#                     "timestamp":
#                     str(
#                         transaction.get(
#                             "transaction_time"
#                         )
#                     )

#                 })


#                 transaction[
#                     "digital_signature"
#                 ] = (
#                     self.digital_signature
#                     .generate_signature(
#                         transaction_data
#                     )
#                 )



#                 saved_transaction = (
#                     self.database
#                     .save_transaction(
#                         transaction
#                     )
#                 )



#                 fraud_alert = {

#                     "transaction_id":
#                     saved_transaction.id,

#                     "risk_score":
#                     fraud_result.get(
#                         "risk_score",
#                         0
#                     ),

#                     "risk_level":
#                     fraud_result.get(
#                         "risk_level",
#                         "HIGH"
#                     ),

#                     "reason":
#                     str(
#                         fraud_result.get(
#                             "rule_matches",
#                             []
#                         )
#                     ),

#                     "action_taken":
#                     "BLOCKED"

#                 }



#                 self.database.save_fraud_log(
#                     saved_transaction.id,
#                     fraud_alert
#                 )



#                 return {

#                     "status":
#                     "BLOCKED",

#                     "transaction_id":
#                     saved_transaction.id,

#                     "risk_level":
#                     fraud_result[
#                         "risk_level"
#                     ],

#                     "reason":
#                     fraud_result[
#                         "rule_matches"
#                     ]

#                 }




#             # ---------------------------------
#             # Encryption
#             # ---------------------------------

#             if self.encryption_manager:


#                 if transaction.get(
#                     "sender_account"
#                 ):


#                     transaction[
#                         "sender_account"
#                     ] = (
#                         self.encryption_manager
#                         .encrypt(
#                             transaction[
#                                 "sender_account"
#                             ]
#                         )
#                     )



#                 if transaction.get(
#                     "receiver_account"
#                 ):


#                     transaction[
#                         "receiver_account"
#                     ] = (
#                         self.encryption_manager
#                         .encrypt(
#                             transaction[
#                                 "receiver_account"
#                             ]
#                         )
#                     )



#             # ---------------------------------
#             # SUCCESS TRANSACTION
#             # ---------------------------------

#             transaction["status"] = "SUCCESS"


#             transaction[
#                 "transaction_time"
#             ] = datetime.now()



#             if "transaction_count" not in transaction:

#                 transaction[
#                     "transaction_count"
#                 ] = 1




#             # ---------------------------------
#             # Generate Digital Signature
#             # ---------------------------------

#             transaction_data = json.dumps({

#                 "transaction_id":
#                 transaction.get(
#                     "transaction_id"
#                 ),

#                 "sender_account":
#                 transaction.get(
#                     "sender_account"
#                 ),

#                 "receiver_account":
#                 transaction.get(
#                     "receiver_account"
#                 ),

#                 "amount":
#                 str(
#                     transaction.get(
#                         "amount"
#                     )
#                 ),

#                 "currency":
#                 transaction.get(
#                     "currency"
#                 ),

#                 "transaction_type":
#                 transaction.get(
#                     "transaction_type"
#                 ),

#                 "timestamp":
#                 str(
#                     transaction.get(
#                         "transaction_time"
#                     )
#                 )

#             })


#             signature = (
#                 self.digital_signature
#                 .generate_signature(
#                     transaction_data
#                 )
#             )


#             transaction[
#                 "digital_signature"
#             ] = signature



#             # ---------------------------------
#             # Save Transaction
#             # ---------------------------------

#             saved = (
#                 self.database
#                 .save_transaction(
#                     transaction
#                 )
#             )



#             return {

#                 "status":
#                 "SUCCESS",

#                 "transaction_id":
#                 saved.id

#             }




#         except Exception as error:


#             return {

#                 "status":
#                 "FAILED",

#                 "reason":
#                 str(error)

#             }




#     # -----------------------------------------
#     # FAILED RESPONSE
#     # -----------------------------------------

#     def failed(
#         self,
#         message
#     ):

#         return {

#             "status":
#             "FAILED",

#             "reason":
#             message

#         }