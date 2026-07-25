class CertificateManager:


    def __init__(self):


        self.trusted_certificates = {


            "BANK001":

            {

                "certificate":
                "CERT_BANK001_RSA",

                "status":
                "VALID"

            },


            "BANK002":

            {

                "certificate":
                "CERT_BANK002_RSA",

                "status":
                "VALID"

            }

        }



    def verify_certificate(self, bank_code):


        if bank_code not in self.trusted_certificates:


            return {


                "valid": False,

                "message":
                "Unknown banking partner"

            }



        certificate = self.trusted_certificates[bank_code]



        if certificate["status"] != "VALID":


            return {


                "valid":False,

                "message":
                "Expired certificate"

            }



        return {


            "valid":True,


            "certificate":
            certificate["certificate"],


            "message":
            "Certificate verified"

        }



    def get_certificate(self, bank_code):


        certificate = self.trusted_certificates.get(bank_code)


        if certificate:

            return certificate["certificate"]


        return None