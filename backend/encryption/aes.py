from cryptography.fernet import Fernet, InvalidToken

from backend.config import AES_SECRET_KEY


# ==========================================
# Initialize AES (Fernet) Cipher
# ==========================================

cipher = Fernet(
    AES_SECRET_KEY.encode()
)


# ==========================================
# Encrypt Data
# ==========================================

def encrypt_data(data: str) -> str:
    """
    Encrypt plaintext using AES (Fernet).
    Returns the encrypted text as a string.
    """

    encrypted = cipher.encrypt(
        data.encode()
    )

    return encrypted.decode()


# ==========================================
# Decrypt Data
# ==========================================

def decrypt_data(encrypted_data: str) -> str:
    """
    Decrypt AES (Fernet) encrypted text.
    Raises InvalidToken if the ciphertext or key is invalid.
    """

    decrypted = cipher.decrypt(
        encrypted_data.encode()
    )

    return decrypted.decode()