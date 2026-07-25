from backend.external_bank.swift_gateway import SwiftGateway
from backend.external_bank.bank_simulator import BankSimulator
from backend.external_bank.digital_signature import DigitalSignature
from backend.external_bank.certificate_manager import CertificateManager



# ==================================================
# TEST DIGITAL SIGNATURE
# ==================================================

print("\n====================")
print("TEST DIGITAL SIGNATURE")
print("====================")


signature_service = DigitalSignature(
    private_key="PRIVATE_KEY",
    public_key="PUBLIC_KEY"
)


message = """

TXN_TEST_001
50000
BANK001

"""


signature = signature_service.generate_signature(
    message
)


print(
    "Generated Signature:",
    signature
)



# ==================================================
# TEST CERTIFICATE
# ==================================================

print("\n====================")
print("TEST CERTIFICATE")
print("====================")


certificate_service = CertificateManager()


certificate = certificate_service.get_certificate(
    "BANK001"
)


print(
    "Certificate:",
    certificate
)



certificate_check = certificate_service.verify_certificate(
    "BANK001"
)


print(
    "Certificate Verification:",
    certificate_check
)



# ==================================================
# TEST BANK SIMULATOR
# ==================================================

print("\n====================")
print("TEST BANK SIMULATOR")
print("====================")


bank = BankSimulator(
    "BANK001"
)


payment = {

    "transaction_id":
    "TXN_TEST_003",


    "sender_account":
    "100000000030",


    "receiver_account":
    "999999999999",


    "amount":
    49000,


    "currency":
    "LKR",


    "digital_signature":
    signature,


    "certificate":
    "CERT_BANK001_RSA"

}


result = bank.receive_payment(
    payment
)



print(
    result
)



# ==================================================
# TEST SWIFT GATEWAY
# ==================================================

print("\n====================")
print("TEST SWIFT GATEWAY")
print("====================")



swift = SwiftGateway(

    certificate_manager=certificate_service,

    digital_signature=signature_service,

    bank_simulator=bank

)



external_payment = {

    "transaction_id":
    "TXN_TEST_001",


    "sender_account":
    "100000000001",


    "receiver_account":
    "999999999999",


    "receiver_bank":
    "BANK001",


    "amount":
    25000,


    "currency":
    "LKR"

}



result = swift.send_payment(
    external_payment
)



print(
    result
)