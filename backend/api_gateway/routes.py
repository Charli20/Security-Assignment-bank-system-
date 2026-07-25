print("ROUTES LOADED")

from backend.database.backup import create_backup
from fastapi import APIRouter, Depends

from backend.authentication.auth_service import verify_token
from backend.authentication.login import router as login_router
from backend.authentication.register import router as register_router

from backend.database.connection import SessionLocal
from backend.database.models import Customer

router = APIRouter()


router.include_router(login_router)
router.include_router(register_router)


@router.get("/")
def home():
    return {"message": "Secure Banking API Running"}


@router.get("/users")
def get_users(current_user=Depends(verify_token)):
    db = SessionLocal()
    try:
        users = db.query(Customer).all()
        return [
            {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "role": user.role,
            }
            for user in users
        ]
    finally:
        db.close()


@router.post("/backup")
def backup_database(current_user=Depends(verify_token)):
    backup_file = create_backup()
    return {
        "message": "Database backup created successfully.",
        "backup_file": backup_file,
    }
