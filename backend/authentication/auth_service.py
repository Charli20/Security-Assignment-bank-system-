from jose import JWTError, jwt

from fastapi import Depends, HTTPException

from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from backend.config import (
    SECRET_KEY,
    ALGORITHM
)


# ==========================================
# HTTP Bearer Authentication
# ==========================================

security = HTTPBearer()


# ==========================================
# Verify JWT Token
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


        # ==================================
        # CHECK TOKEN TYPE
        # ==================================

        token_type = payload.get("type")


        if token_type != "access_token":

            raise HTTPException(

                status_code=401,

                detail="Invalid token type"

            )


        # ==================================
        # CHECK USERNAME
        # ==================================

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