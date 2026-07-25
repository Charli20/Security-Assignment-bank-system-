from cryptography.fernet import Fernet

from backend.encryption.rsa_encrypt import (
    encrypt_with_rsa,
    decrypt_with_rsa
)


# Generate AES key
def generate_aes_key():

    key = Fernet.generate_key()

    return key



# Encrypt data using AES
def encrypt_data_aes(data, aes_key):

    cipher = Fernet(aes_key)

    encrypted_data = cipher.encrypt(
        data.encode()
    )

    return encrypted_data



# Decrypt data using AES
def decrypt_data_aes(encrypted_data, aes_key):

    cipher = Fernet(aes_key)

    decrypted_data = cipher.decrypt(
        encrypted_data
    )

    return decrypted_data.decode()



# Hybrid Encryption
def hybrid_encrypt(data):

    # 1. Generate AES key
    aes_key = generate_aes_key()


    # 2. Encrypt data using AES
    encrypted_data = encrypt_data_aes(
        data,
        aes_key
    )


    # 3. Encrypt AES key using RSA
    encrypted_aes_key = encrypt_with_rsa(
        aes_key
    )


    return {
        "encrypted_data": encrypted_data,
        "encrypted_key": encrypted_aes_key
    }



# Hybrid Decryption
def hybrid_decrypt(
    encrypted_data,
    encrypted_key
):

    # 1. Decrypt AES key using RSA private key
    aes_key = decrypt_with_rsa(
        encrypted_key
    )


    # 2. Decrypt data using AES
    decrypted_data = decrypt_data_aes(
        encrypted_data,
        aes_key
    )


    return decrypted_data