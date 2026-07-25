from fastapi import APIRouter, Request, Depends

from backend.authentication.service import (
    register_customer,
    authenticate_user,
    verify_login_otp,
    complete_registration,
    logout_user,
    create_mfa,
    verify_mfa_code,
)
from backend.authentication.jwt import verify_token

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register")
def register(username: str, email: str, password: str, phone: str = None):
    return register_customer(username, email, password, phone)


@router.post("/register/verify")
def register_verify(email: str, otp: str):
    return complete_registration(email, otp)


@router.post("/login")
def login(request: Request, username: str, password: str):
    ip_address = request.client.host
    return authenticate_user(username, password, ip_address)


@router.post("/verify-otp")
def verify_otp_login(email: str, otp: str):
    return verify_login_otp(email, otp)


@router.post("/logout")
def logout(user=Depends(verify_token)):
    return logout_user(user["sub"])


@router.get("/me")
def current_user(user=Depends(verify_token)):
    return {
        "username": user["sub"],
        "role": user["role"],
        "customer_id": user["customer_id"],
    }


@router.post("/mfa/generate")
def generate_mfa(email: str):
    return create_mfa(email)


@router.post("/mfa/verify")
def verify_mfa(email: str, otp: str):
    return verify_mfa_code(email, otp)
