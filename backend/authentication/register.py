from fastapi import APIRouter

from backend.authentication.service import register_customer, complete_registration

router = APIRouter()


@router.post("/register")
def register(username: str, email: str, password: str, phone: str = None):
    return register_customer(username, email, password, phone)


@router.post("/register/verify")
def register_verify(email: str, otp: str):
    return complete_registration(email, otp)
