from datetime import datetime, timedelta, timezone

from jose import jwt, JWTError

from fastapi import Depends, HTTPException

from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from backend.config import (
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES
)


# ==========================================
# Bearer Token Security
# ==========================================

security = HTTPBearer()


# ==========================================
# Create Access Token
# ==========================================

def create_access_token(data: dict) -> str:

    to_encode = data.copy()

    now = datetime.now(timezone.utc)

    expire = now + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update(
        {
            "iat": now,
            "exp": expire,
            "type": "access_token"
        }
    )


    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


    return encoded_jwt



# ==========================================
# Verify Access Token
# ==========================================

def verify_token(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):

    token = credentials.credentials


    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )


        # Check token type

        token_type = payload.get("type")


        if token_type != "access_token":

            raise HTTPException(
                status_code=401,
                detail="Invalid token type"
            )


        # Check username

        username = payload.get("sub")


        if username is None:

            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )


        return payload



    except JWTError:


        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )
# from datetime import datetime, timedelta, timezone
# from jose import jwt

# from backend.config import (
#     SECRET_KEY,
#     ALGORITHM,
#     ACCESS_TOKEN_EXPIRE_MINUTES
# )


# def create_access_token(data: dict) -> str:

#     to_encode = data.copy()


#     expire = datetime.now(timezone.utc) + timedelta(
#         minutes=ACCESS_TOKEN_EXPIRE_MINUTES
#     )


#     to_encode.update(
#         {
#             "exp": expire
#         }
#     )


#     encoded_jwt = jwt.encode(
#         to_encode,
#         SECRET_KEY,
#         algorithm=ALGORITHM
#     )


#     return encoded_jwt