from cryptography.fernet import Fernet, InvalidToken

from backend.encryption.aes import (
    encrypt_data,
    decrypt_data
)

from backend.config import AES_SECRET_KEY


print("========================================")
print("AES ENCRYPTION SECURITY TEST")
print("========================================")


# ========================================
# TEST 1 - Encrypt Data
# ========================================

plaintext = "100000000001"

print("\nTEST 1 : Encrypt Data")
print("----------------------------")

print("Original Data:")
print(plaintext)

encrypted = encrypt_data(plaintext)

print("\nEncrypted Data:")
print(encrypted)

if encrypted != plaintext:
    print("\nSUCCESS : Data encrypted")
else:
    print("\nFAILED : Encryption failed")


# ========================================
# TEST 2 - Decrypt Data
# ========================================

print("\nTEST 2 : Decrypt Data")
print("----------------------------")

decrypted = decrypt_data(encrypted)

print("Decrypted Data:")
print(decrypted)

if decrypted == plaintext:
    print("\nSUCCESS : Original data recovered")
else:
    print("\nFAILED : Decryption failed")


# ========================================
# TEST 3 - Encrypt Same Data Again
# ========================================

print("\nTEST 3 : Encrypt Same Data Twice")
print("----------------------------")

encrypted2 = encrypt_data(plaintext)

print("Encrypted #1")
print(encrypted)

print("\nEncrypted #2")
print(encrypted2)

if encrypted != encrypted2:
    print("\nSUCCESS : Different ciphertext generated")
else:
    print("\nFAILED : Ciphertexts are identical")


# ========================================
# TEST 4 - Wrong Key Test
# ========================================

print("\nTEST 4 : Wrong Key")
print("----------------------------")

wrong_key = Fernet.generate_key()
wrong_cipher = Fernet(wrong_key)

try:

    wrong_cipher.decrypt(
        encrypted.encode()
    )

    print("FAILED : Wrong key decrypted data")

except InvalidToken:

    print("SUCCESS : Wrong key rejected")


# ========================================
# TEST 5 - Long Banking Data
# ========================================

print("\nTEST 5 : Banking Information")
print("----------------------------")

banking_data = """
Customer : Manjitha Test
Account  : 100000000001
NIC      : 200012345678
Balance  : 750000
"""

encrypted_banking = encrypt_data(
    banking_data
)

decrypted_banking = decrypt_data(
    encrypted_banking
)

print("Original Banking Data")
print(banking_data)

print("\nEncrypted Banking Data")
print(encrypted_banking)

print("\nRecovered Banking Data")
print(decrypted_banking)

if banking_data == decrypted_banking:
    print("\nSUCCESS : Banking data protected")
else:
    print("\nFAILED")


print("\n========================================")
print("AES TEST COMPLETED")
print("========================================")