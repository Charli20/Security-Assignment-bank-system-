from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

import os


# ==========================================
# Key Storage Location
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)


PRIVATE_KEY_PATH = os.path.join(
    BASE_DIR,
    "private_key.pem"
)


PUBLIC_KEY_PATH = os.path.join(
    BASE_DIR,
    "public_key.pem"
)



# ==========================================
# Generate RSA Keys
# ==========================================

private_key = rsa.generate_private_key(

    public_exponent=65537,

    key_size=2048

)


public_key = private_key.public_key()



# ==========================================
# Save Private Key
# ==========================================

with open(
    PRIVATE_KEY_PATH,
    "wb"
) as file:

    file.write(

        private_key.private_bytes(

            encoding=serialization.Encoding.PEM,

            format=serialization.PrivateFormat.TraditionalOpenSSL,

            encryption_algorithm=serialization.NoEncryption()

        )

    )



# ==========================================
# Save Public Key
# ==========================================

with open(
    PUBLIC_KEY_PATH,
    "wb"
) as file:

    file.write(

        public_key.public_bytes(

            encoding=serialization.Encoding.PEM,

            format=serialization.PublicFormat.SubjectPublicKeyInfo

        )

    )



print("================================")
print("RSA KEY GENERATION COMPLETE")
print("================================")

print("\nPrivate Key:")
print(PRIVATE_KEY_PATH)

print("\nPublic Key:")
print(PUBLIC_KEY_PATH)