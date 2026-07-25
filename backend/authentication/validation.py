import re
from fastapi import HTTPException


# ==========================================
# Username Validation
# ==========================================

def validate_username(username: str):

    if not username:
        raise HTTPException(
            status_code=400,
            detail="Username required"
        )


    if len(username) < 4:

        raise HTTPException(
            status_code=400,
            detail="Username must contain at least 4 characters"
        )


    if not re.match(
        "^[a-zA-Z0-9_]+$",
        username
    ):

        raise HTTPException(
            status_code=400,
            detail="Username contains invalid characters"
        )


    return True



# ==========================================
# Email Validation
# ==========================================

def validate_email(email: str):

    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"


    if not re.match(pattern,email):

        raise HTTPException(
            status_code=400,
            detail="Invalid email format"
        )


    return True



# ==========================================
# Password Validation
# ==========================================

def validate_password(password:str):


    if len(password) < 8:

        raise HTTPException(
            status_code=400,
            detail="Password must contain minimum 8 characters"
        )


    if not re.search(
        "[A-Z]",
        password
    ):

        raise HTTPException(
            status_code=400,
            detail="Password requires uppercase letter"
        )


    if not re.search(
        "[0-9]",
        password
    ):

        raise HTTPException(
            status_code=400,
            detail="Password requires number"
        )


    if not re.search(
        "[!@#$%^&*]",
        password
    ):

        raise HTTPException(
            status_code=400,
            detail="Password requires special character"
        )


    return True