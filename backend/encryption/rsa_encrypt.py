from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import hashes

import os


BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


PUBLIC_KEY_PATH = os.path.join(
    BASE_DIR,
    "public_key.pem"
)


PRIVATE_KEY_PATH = os.path.join(
    BASE_DIR,
    "private_key.pem"
)



# ==========================================
# Load Public Key
# ==========================================

def load_public_key():

    with open(
        PUBLIC_KEY_PATH,
        "rb"
    ) as file:

        return serialization.load_pem_public_key(
            file.read()
        )



# ==========================================
# Load Private Key
# ==========================================

def load_private_key():

    with open(
        PRIVATE_KEY_PATH,
        "rb"
    ) as file:

        return serialization.load_pem_private_key(
            file.read(),
            password=None
        )



# ==========================================
# RSA Encryption
# ==========================================

def encrypt_with_rsa(data):

    public_key = load_public_key()


    encrypted = public_key.encrypt(

        data,

        padding.OAEP(

            mgf=padding.MGF1(
                algorithm=hashes.SHA256()
            ),

            algorithm=hashes.SHA256(),

            label=None
        )
    )


    return encrypted



# ==========================================
# RSA Decryption
# ==========================================

def decrypt_with_rsa(data):

    private_key = load_private_key()


    decrypted = private_key.decrypt(

        data,

        padding.OAEP(

            mgf=padding.MGF1(
                algorithm=hashes.SHA256()
            ),

            algorithm=hashes.SHA256(),

            label=None
        )
    )


    return decrypted