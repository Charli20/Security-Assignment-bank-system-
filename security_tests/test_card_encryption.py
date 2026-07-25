from backend.encryption.card_encryption import (
    encrypt_card_number,
    decrypt_card_number
)

from cryptography.fernet import InvalidToken


print("==============================")
print("CARD ENCRYPTION SECURITY TEST")
print("==============================")


# ==========================================
# TEST 1 : Card Encryption
# ==========================================

print("\nTEST 1 : Card Number Encryption")


original_card = "4567-1234-9876-1111"


encrypted_card = encrypt_card_number(
    original_card
)


print("\nOriginal Card:")
print(original_card)


print("\nEncrypted Card:")
print(encrypted_card)


if original_card != encrypted_card:

    print("\nSUCCESS : Card encrypted")

else:

    print("\nFAILED : Card not encrypted")



# ==========================================
# TEST 2 : Card Decryption
# ==========================================

print("\n\nTEST 2 : Card Number Decryption")


decrypted_card = decrypt_card_number(
    encrypted_card
)


print("\nRecovered Card:")
print(decrypted_card)


if decrypted_card == original_card:

    print("\nSUCCESS : Card recovered")

else:

    print("\nFAILED : Wrong decrypted card")



# ==========================================
# TEST 3 : Sensitive Card Data Protection
# ==========================================

print("\n\nTEST 3 : Sensitive Banking Card Data")


card_data = {

    "customer": "Manjitha",

    "card_number":
    "4567-1234-9876-1111",

    "expiry":
    "12/28",

    "cvv":
    "123"

}


encrypted_data = encrypt_card_number(
    str(card_data)
)


print("\nEncrypted Card Data:")
print(encrypted_data)



recovered_data = decrypt_card_number(
    encrypted_data
)


print("\nRecovered Card Data:")
print(recovered_data)


if "4567-1234-9876-1111" in recovered_data:

    print("\nSUCCESS : Sensitive card data protected")

else:

    print("\nFAILED : Card data mismatch")



# ==========================================
# TEST 4 : Tampered Ciphertext
# ==========================================

print("\n\nTEST 4 : Tampered Ciphertext Test")


modified_card = (
    encrypted_card[:-5]
    +
    "xxxxx"
)


try:

    decrypt_card_number(
        modified_card
    )


    print(
        "FAILED : Modified ciphertext accepted"
    )


except InvalidToken:


    print(
        "SUCCESS : Modified ciphertext rejected"
    )



# ==========================================
# TEST 5 : Different Encryption Output
# ==========================================

print("\n\nTEST 5 : Encryption Randomness")


encrypted_again = encrypt_card_number(
    original_card
)


print("\nFirst Encryption:")
print(encrypted_card)


print("\nSecond Encryption:")
print(encrypted_again)



if encrypted_card != encrypted_again:

    print(
        "\nSUCCESS : Same card creates different ciphertext"
    )

else:

    print(
        "\nFAILED : Ciphertext reused"
    )



print("\n==============================")
print("CARD ENCRYPTION TEST COMPLETE")
print("==============================")