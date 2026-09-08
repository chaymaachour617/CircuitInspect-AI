from app.core.security import hash_password
from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.schemas.user_schema import UserCreate, UserUpdate


class UserService:

    def __init__(self, repository: UserRepository):
        self.repository = repository

    # ==========================
    # CREATE
    # ==========================
    def create_user(self, user_data: UserCreate):

        existing_user = self.repository.get_by_email(user_data.email)

        if existing_user:
            raise ValueError("Email already exists.")

        user = User(
            first_name=user_data.first_name,
            last_name=user_data.last_name,
            email=user_data.email,
            hashed_password=hash_password(user_data.password),
            role=user_data.role,
            is_active=user_data.is_active
        )

        return self.repository.create(user)

    # ==========================
    # GET ALL
    # ==========================
    def get_all_users(self):
        return self.repository.get_all()

    # ==========================
    # GET BY ID
    # ==========================
    def get_user_by_id(self, user_id: int):

        user = self.repository.get_by_id(user_id)

        if not user:
            raise ValueError("User not found.")

        return user

    # ==========================
    # GET BY EMAIL
    # ==========================
    def get_user_by_email(self, email: str):

        return self.repository.get_by_email(email)

    # ==========================
    # UPDATE
    # ==========================
    def update_user(self, user_id: int, user_data: UserUpdate):

        user = self.repository.get_by_id(user_id)

        if not user:
            raise ValueError("User not found.")

        update_data = user_data.model_dump(exclude_unset=True)

        if "first_name" in update_data:
            user.first_name = update_data["first_name"]

        if "last_name" in update_data:
            user.last_name = update_data["last_name"]

        if "email" in update_data:

            existing_user = self.repository.get_by_email(update_data["email"])

            if existing_user and existing_user.id != user.id:
                raise ValueError("Email already exists.")

            user.email = update_data["email"]

        if "role" in update_data:
            user.role = update_data["role"]

        if "is_active" in update_data:
            user.is_active = update_data["is_active"]

        if "password" in update_data:
            user.hashed_password = hash_password(update_data["password"])

        return self.repository.update(user)

    # ==========================
    # DELETE
    # ==========================
    def delete_user(self, user_id: int):

        user = self.repository.get_by_id(user_id)

        if not user:
            raise ValueError("User not found.")

        self.repository.delete(user)