from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization


def load_private_key():

    with open(
        "encryption/private_key.pem",
        "rb"
    ) as file:

        return serialization.load_pem_private_key(
            file.read(),
            password=None
        )



def load_public_key():

    with open(
        "encryption/public_key.pem",
        "rb"
    ) as file:

        return serialization.load_pem_public_key(
            file.read()
        )



def create_signature(data):

    private_key = load_private_key()

    signature = private_key.sign(
        data.encode(),
        padding.PKCS1v15(),
        hashes.SHA256()
    )

    return signature



def verify_signature(data, signature):

    public_key = load_public_key()

    try:

        public_key.verify(
            signature,
            data.encode(),
            padding.PKCS1v15(),
            hashes.SHA256()
        )

        return True

    except:

        return False