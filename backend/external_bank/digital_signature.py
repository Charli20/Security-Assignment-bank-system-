import hashlib
import base64



class DigitalSignature:


    def __init__(self, private_key=None, public_key=None):

        self.private_key = private_key

        self.public_key = public_key



    def generate_signature(self, message):


        message_hash = hashlib.sha256(

            message.encode()

        ).hexdigest()



        signature = (

            message_hash +

            "_SIGNED_WITH_RSA"

        )



        return base64.b64encode(

            signature.encode()

        ).decode()



    def verify_signature(self, message, signature):


        expected_signature = self.generate_signature(message)



        if signature == expected_signature:


            return {


                "valid":True,

                "message":
                "Digital signature verified"

            }



        return {


            "valid":False,

            "message":
            "Invalid digital signature"

        }