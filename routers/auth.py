from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from models.user import User

from schemas.auth import (
    LoginRequest,
    LoginResponse,
    RegisterRequest,
    RegisterResponse
)

from schemas.user import UserResponse

from security.auth import (
    ACCESS_TOKEN_EXPIRE_MINUTES,
    get_current_user
)

from services.auth import (
    login_user,
    register_user
)


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=RegisterResponse
)
def register(
    data: RegisterRequest,
    db: Session = Depends(get_db)
):

    user = register_user(
        db=db,
        email=data.email,
        password=data.password,
        full_name=data.full_name
    )

    return {
        "message": "Đăng ký tài khoản thành công",
        "data": user
    }


@router.post(
    "/login",
    response_model=LoginResponse
)
def login(
    data: LoginRequest,
    db: Session = Depends(get_db)
):

    token = login_user(
        db=db,
        email=data.email,
        password=data.password
    )

    return {
        "access_token": token,
        "token_type": "bearer",
        "expires_in": ACCESS_TOKEN_EXPIRE_MINUTES * 60
    }


@router.get(
    "/me",
    response_model=UserResponse
)
def get_me(
    current_user: User = Depends(get_current_user)
):

    return current_user