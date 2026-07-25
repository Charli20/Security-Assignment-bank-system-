class BankSimulator:


    def __init__(self, bank_code):

        self.bank_code = bank_code



    def receive_payment(self, payment_message):


        required_fields = [

            "transaction_id",

            "sender_account",

            "receiver_account",

            "amount",

            "currency",

            "digital_signature",

            "certificate"

        ]


        for field in required_fields:


            if field not in payment_message:


                return {

                    "status": "FAILED",

                    "message": f"Missing {field}"

                }



        return {


            "status": "SUCCESS",


            "bank_code": self.bank_code,


            "transaction_id":
            payment_message["transaction_id"],


            "receiver_account":
            payment_message["receiver_account"],


            "digital_signature":
            payment_message["digital_signature"],


            "certificate":
            payment_message["certificate"],


            "message":
            "Payment accepted by external bank"

        }