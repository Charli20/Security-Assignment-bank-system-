from fastapi import APIRouter, Depends

from backend.authentication.rbac import admin_required


router = APIRouter()


@router.get("/admin/dashboard")
def admin_dashboard(
    user=Depends(admin_required())
):

    return {

        "message":
        "Welcome Admin",

        "user":
        user["sub"]

    }