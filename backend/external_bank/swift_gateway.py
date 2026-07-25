from datetime import datetime



class SwiftGateway:


    def __init__(
        self,
        certificate_manager,
        digital_signature,
        bank_simulator
    ):

        self.certificate_manager = certificate_manager

        self.digital_signature = digital_signature

        self.bank_simulator = bank_simulator



    def send_payment(self, transaction):


        bank_code = transaction.get(
            "receiver_bank"
        )



        # Certificate verification

        certificate_check = (

            self.certificate_manager

            .verify_certificate(

                bank_code

            )

        )



        if not certificate_check["valid"]:


            return {


                "status":"FAILED",

                "reason":
                certificate_check["message"]

            }



        # Create SWIFT message


        swift_message = {


            "transaction_id":

            transaction["transaction_id"],



            "sender_account":

            transaction["sender_account"],



            "receiver_account":

            transaction["receiver_account"],



            "amount":

            transaction["amount"],



            "currency":

            transaction["currency"],



            "certificate":

            certificate_check["certificate"],



            "transfer_time":

            str(datetime.now())

        }



        message_string = str(swift_message)



        signature = (

            self.digital_signature

            .generate_signature(

                message_string

            )

        )



        swift_message["digital_signature"] = signature



        # Send external payment


        response = (

            self.bank_simulator

            .receive_payment(

                swift_message

            )

        )



        return response