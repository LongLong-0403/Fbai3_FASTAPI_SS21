import re


def validate_password(password: str):

    if len(password) < 8:
        return False, "Mật khẩu phải có ít nhất 8 ký tự"

    if not re.search(r"[A-Z]", password):
        return False, "Mật khẩu phải có ít nhất một chữ hoa"

    if not re.search(r"[a-z]", password):
        return False, "Mật khẩu phải có ít nhất một chữ thường"

    if not re.search(r"\d", password):
        return False, "Mật khẩu phải có ít nhất một chữ số"

    return True, None

from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models.user_model import UserModel
from schemas.auth_schema import RegisterRequest

from utils.password import hash_password


def register_user(
    payload: RegisterRequest,
    db: Session
):

    # Kiểm tra email đã tồn tại
    existing_user = (
        db.query(UserModel)
        .filter(UserModel.email == payload.email)
        .first()
    )

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email đã được sử dụng"
        )

    # Validate password
    valid, message = validate_password(
        payload.password
    )

    if not valid:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=message
        )

    # Hash password
    password_hash = hash_password(
        payload.password
    )

    # Tạo user
    user = UserModel(
        email=payload.email,
        password_hash=password_hash,
        full_name=payload.full_name,
        role="student",
        is_active=True
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user