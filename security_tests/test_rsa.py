from backend.encryption.rsa_encrypt import (
    encrypt_with_rsa,
    decrypt_with_rsa
)

from cryptography.exceptions import InvalidSignature


print("==============================")
print("RSA ENCRYPTION SECURITY TEST")
print("==============================")


# ==================================
# TEST 1
# Basic RSA Encryption
# ==================================

print("\nTEST 1 : RSA Encryption")


original_data = b"Secure Banking Account Data"


print("\nOriginal Data:")
print(original_data.decode())


encrypted_data = encrypt_with_rsa(
    original_data
)


print("\nEncrypted Data:")
print(encrypted_data)



# ==================================
# TEST 2
# RSA Decryption
# ==================================

print("\nTEST 2 : RSA Decryption")


decrypted_data = decrypt_with_rsa(
    encrypted_data
)


print("\nDecrypted Data:")
print(
    decrypted_data.decode()
)



if decrypted_data == original_data:

    print(
        "SUCCESS : RSA encryption/decryption successful"
    )

else:

    print(
        "FAILED : Data mismatch"
    )



# ==================================
# TEST 3
# Sensitive Banking Data
# ==================================

print("\nTEST 3 : Banking Data Protection")


bank_data = """

Customer : Manjitha

Account :
100000000001

Card :
4567-1234-9876-1111

Balance :
500000 LKR

"""


encrypted_bank_data = encrypt_with_rsa(
    bank_data.encode()
)


print("\nEncrypted Banking Data:")
print(encrypted_bank_data)



recovered_data = decrypt_with_rsa(
    encrypted_bank_data
)


print("\nRecovered Banking Data:")
print(
    recovered_data.decode()
)


if recovered_data.decode() == bank_data:

    print(
        "SUCCESS : Banking data recovered"
    )

else:

    print(
        "FAILED : Recovery failed"
    )



# ==================================
# TEST 4
# Tampered Data Test
# ==================================

print("\nTEST 4 : Tampered Ciphertext Test")


try:

    modified_data = (
        encrypted_data[:-1]
        +
        b"x"
    )


    decrypt_with_rsa(
        modified_data
    )


    print(
        "FAILED : Modified ciphertext accepted"
    )


except Exception:

    print(
        "SUCCESS : Modified ciphertext rejected"
    )



print(
"\n=============================="
)

print(
"RSA SECURITY TEST COMPLETE"
)

print(
"=============================="
)