from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.security import (
    decode_access_token,
    extract_user_id
)
from app.database.database import get_db
from app.models.user import User
from app.repositories.user_repository import UserRepository

# ======================================================
# HTTP Bearer
# ======================================================

security = HTTPBearer()


# ======================================================
# Get Current User
# ======================================================

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid or expired token."
    )

    try:

        token = credentials.credentials

        payload = decode_access_token(token)

        user_id = extract_user_id(payload)

    except Exception:

        raise credentials_exception

    repository = UserRepository(db)

    user = repository.get_by_id(user_id)

    if user is None:

        raise credentials_exception

    return user


# ======================================================
# Admin Only
# ======================================================

def get_current_admin(
    current_user: User = Depends(get_current_user)
) -> User:

    if current_user.role.value != "ADMIN":

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Administrator privileges required."
        )

    return current_user


# ======================================================
# Engineer Only
# ======================================================

def get_current_engineer(
    current_user: User = Depends(get_current_user)
) -> User:

    if current_user.role.value != "ENGINEER":

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Engineer privileges required."
        )

    return current_user


# ======================================================
# Operator Only
# ======================================================

def get_current_operator(
    current_user: User = Depends(get_current_user)
) -> User:

    if current_user.role.value != "OPERATOR":

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Operator privileges required."
        )

    return current_user