from backend.encryption.hybrid_encryption import (
    hybrid_encrypt,
    hybrid_decrypt
)

import base64


# ==========================================
# Encrypt Value
# ==========================================

def encrypt_value(value):

    encrypted = hybrid_encrypt(
        str(value)
    )


    return {

        "data":
        base64.b64encode(
            encrypted["encrypted_data"]
        ).decode(),


        "key":
        base64.b64encode(
            encrypted["encrypted_key"]
        ).decode()

    }



# ==========================================
# Decrypt Value
# ==========================================

def decrypt_value(data, key):

    encrypted_data = base64.b64decode(
        data
    )


    encrypted_key = base64.b64decode(
        key
    )


    return hybrid_decrypt(
        encrypted_data,
        encrypted_key
    )