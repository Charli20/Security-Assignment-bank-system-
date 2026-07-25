from fastapi import APIRouter, Request

from backend.authentication.service import authenticate_user, verify_login_otp

router = APIRouter()


@router.post("/login")
def login(request: Request, username: str, password: str):
    ip_address = request.client.host if request.client else "unknown"
    return authenticate_user(username, password, ip_address)


@router.post("/verify-otp")
def verify_otp(request: Request, email: str, otp: str):
    return verify_login_otp(email, otp)
