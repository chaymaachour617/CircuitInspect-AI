from app.core.security import (
    create_access_token,
    verify_password
)

from app.repositories.user_repository import UserRepository
from app.schemas.auth_schema import (
    LoginRequest,
    TokenResponse
)


class AuthService:

    def __init__(
        self,
        repository: UserRepository
    ):
        self.repository = repository

    # ======================================================
    # Login
    # ======================================================

    def login(
        self,
        login_data: LoginRequest
    ) -> TokenResponse:

        # -----------------------------
        # Check if user exists
        # -----------------------------
        user = self.repository.get_by_email(
            login_data.email
        )

        if user is None:
            raise ValueError(
                "Invalid email or password."
            )

        # -----------------------------
        # Verify password
        # -----------------------------
        if not verify_password(
            login_data.password,
            user.hashed_password
        ):
            raise ValueError(
                "Invalid email or password."
            )

        # -----------------------------
        # Generate JWT
        # -----------------------------
        access_token = create_access_token(
            {
                "sub": str(user.id),
                "email": user.email,
                "role": user.role.value
            }
        )

        # -----------------------------
        # Return Token
        # -----------------------------
        return TokenResponse(
            access_token=access_token,
            token_type="bearer"
        )