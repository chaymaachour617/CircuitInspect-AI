from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.repositories.user_repository import UserRepository
from app.schemas.user_schema import UserCreate, UserUpdate, UserResponse
from app.services.user_service import UserService

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# ==========================
# CREATE USER
# ==========================
@router.post("/", response_model=UserResponse)
def create_user(user_data: UserCreate, db: Session = Depends(get_db)):

    repository = UserRepository(db)
    service = UserService(repository)

    try:
        return service.create_user(user_data)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# ==========================
# GET ALL USERS
# ==========================
@router.get("/", response_model=list[UserResponse])
def get_all_users(db: Session = Depends(get_db)):

    repository = UserRepository(db)
    service = UserService(repository)

    return service.get_all_users()


# ==========================
# GET USER BY ID
# ==========================
@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):

    repository = UserRepository(db)
    service = UserService(repository)

    try:
        return service.get_user_by_id(user_id)

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


# ==========================
# UPDATE USER
# ==========================
@router.put("/{user_id}", response_model=UserResponse)
def update_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db)
):

    repository = UserRepository(db)
    service = UserService(repository)

    try:
        return service.update_user(user_id, user_data)

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


# ==========================
# DELETE USER
# ==========================
@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):

    repository = UserRepository(db)
    service = UserService(repository)

    try:
        service.delete_user(user_id)

        return {
            "message": "User deleted successfully."
        }

    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))