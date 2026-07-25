from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError


password_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    """
    Convert plain password into secure Argon2 hash.
    Store only this hash in the database.
    """
    return password_hasher.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    """
    Verify entered password against stored hash.
    Returns True if password matches.
    """

    try:
        return password_hasher.verify(
            hashed_password,
            plain_password
        )

    except VerifyMismatchError:
        return False

    except Exception:
        return False