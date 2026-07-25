from backend.encryption.aes import (
    encrypt_data,
    decrypt_data
)


# ==========================================
# CARD NUMBER ENCRYPTION
# ==========================================

def encrypt_card_number(card_number: str):

    return encrypt_data(
        card_number
    )



def decrypt_card_number(encrypted_card: str):

    return decrypt_data(
        encrypted_card
    )



# ==========================================
# EXPIRY DATE ENCRYPTION
# ==========================================

def encrypt_expiry(expiry_date: str):

    return encrypt_data(
        expiry_date
    )



def decrypt_expiry(encrypted_expiry: str):

    return decrypt_data(
        encrypted_expiry
    )



# ==========================================
# CVV ENCRYPTION
# ==========================================

def encrypt_cvv(cvv: str):

    return encrypt_data(
        cvv
    )



def decrypt_cvv(encrypted_cvv: str):

    return decrypt_data(
        encrypted_cvv
    )



# ==========================================
# COMPLETE CARD DATA ENCRYPTION
# ==========================================

def encrypt_card_data(card_data: dict):

    return {

        "customer":
            card_data["customer"],

        "card_number":
            encrypt_card_number(
                card_data["card_number"]
            ),

        "expiry":
            encrypt_expiry(
                card_data["expiry"]
            ),

        "cvv":
            encrypt_cvv(
                card_data["cvv"]
            )
    }



# ==========================================
# COMPLETE CARD DATA DECRYPTION
# ==========================================

def decrypt_card_data(encrypted_data: dict):

    return {

        "customer":
            encrypted_data["customer"],

        "card_number":
            decrypt_card_number(
                encrypted_data["card_number"]
            ),

        "expiry":
            decrypt_expiry(
                encrypted_data["expiry"]
            ),

        "cvv":
            decrypt_cvv(
                encrypted_data["cvv"]
            )
    }