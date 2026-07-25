from fastapi import Depends, HTTPException

from backend.authentication.auth_service import verify_token



# ==========================================
# Check User Role
# ==========================================

def require_role(required_role: str):

    def role_checker(
        user=Depends(verify_token)
    ):

        user_role = user.get("role")


        if user_role != required_role:

            raise HTTPException(

                status_code=403,

                detail="Access denied"

            )


        return user


    return role_checker



# ==========================================
# Admin Permission
# ==========================================

def admin_required():

    return require_role(
        "admin"
    )



# ==========================================
# Customer Permission
# ==========================================

def customer_required():

    return require_role(
        "customer"
    )