from backend.encryption.banking_encryption import (
    encrypt_value,
    decrypt_value
)

print("========================================")
print("HYBRID ENCRYPTION TEST")
print("========================================")


# ========================================
# TEST 1
# ========================================

plaintext = "100000000001"

print("\nTEST 1 : Encrypt Value")
print("----------------------------")

encrypted = encrypt_value(
    plaintext
)

print("Original Data")
print(plaintext)

print("\nEncrypted AES Data")
print(encrypted["data"])

print("\nEncrypted AES Key")
print(encrypted["key"])


# ========================================
# TEST 2
# ========================================

print("\nTEST 2 : Decrypt Value")
print("----------------------------")

decrypted = decrypt_value(
    encrypted["data"],
    encrypted["key"]
)

print("Recovered Data")
print(decrypted)

if decrypted == plaintext:

    print("\nSUCCESS : Hybrid decryption successful")

else:

    print("\nFAILED")


# ========================================
# TEST 3
# ========================================

print("\nTEST 3 : Sensitive Banking Data")
print("----------------------------")

banking_data = """
Customer : Manjitha
Account  : 100000000001
Card     : 4567-1234-9876-1111
Amount   : 500000
"""

encrypted_bank = encrypt_value(
    banking_data
)

decrypted_bank = decrypt_value(
    encrypted_bank["data"],
    encrypted_bank["key"]
)

print("Original Data")
print(banking_data)

print("\nEncrypted Data")
print(encrypted_bank["data"])

print("\nRecovered Data")
print(decrypted_bank)

if banking_data == decrypted_bank:

    print("\nSUCCESS : Banking data recovered")

else:

    print("\nFAILED")


print("\n========================================")
print("HYBRID ENCRYPTION TEST COMPLETED")
print("========================================")