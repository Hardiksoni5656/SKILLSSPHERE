from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.deps import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin
from app.utils.security import hash_password, verify_password
from app.utils.jwt import create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

# ADMIN CREDENTIALS

ADMIN_EMAIL = "sonihardik590@gmail.com"

ADMIN_PASSWORD = "Hardiksoni@9131"

# REGISTER

@router.post("/register")
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    hashed_password = hash_password(
        user.password
    )

    # DEFAULT ROLE

    role = "user"

    # ADMIN DETECTION

    if (
        user.email == ADMIN_EMAIL and
        user.password == ADMIN_PASSWORD
    ):

        role = "admin"

    new_user = User(
        fullname=user.fullname,
        email=user.email,
        password=hashed_password,
        role=role
    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return {
        "message": "User registered successfully",
        "role": role
    }

# LOGIN

@router.post("/login")
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user:

        raise HTTPException(
            status_code=400,
            detail="Invalid credentials"
        )

    valid_password = verify_password(
        user.password,
        existing_user.password
    )

    if not valid_password:

        raise HTTPException(
            status_code=400,
            detail="Invalid credentials"
        )

    token = create_access_token({
        "sub": existing_user.email
    })

    return {
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": existing_user.id,
            "fullname": existing_user.fullname,
            "email": existing_user.email,
            "role": existing_user.role
        }
    }