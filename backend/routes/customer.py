from fastapi import APIRouter, Depends

from backend.authentication.rbac import customer_required


router = APIRouter()



@router.get("/customer/profile")
def customer_profile(
    user=Depends(customer_required())
):

    return {

        "message":
        "Welcome Customer",

        "user":
        user["sub"]

    }