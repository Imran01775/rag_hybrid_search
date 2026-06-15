from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.services.user_service import UserService

from app.schemas.user_schema import (
    UserCreate,
    UserResponse
)

user_router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@user_router.post(
    "/",
    response_model=UserResponse
)
def create_user(
        user: UserCreate,
        db: Session = Depends(get_db)
):
    return UserService.create_user(
        db,
        user
    )

@user_router.get("/")
def get_users(
        db: Session = Depends(get_db)
):
    return UserService.get_users(db)

@user_router.get("/{user_id}")
def get_user(
        user_id: int,
        db: Session = Depends(get_db)
):
    user = UserService.get_user(
        db,
        user_id
    )

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user

@user_router.put("/{user_id}")
def update_user(
        user_id: int,
        user: UserCreate,
        db: Session = Depends(get_db)
):
    return UserService.update_user(
        db,
        user_id,
        user
    )

@user_router.delete("/{user_id}")
def delete_user(
        user_id: int,
        db: Session = Depends(get_db)
):
    return UserService.delete_user(
        db,
        user_id
    )