from datetime import UTC, datetime, timedelta
from typing import Any

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings

# ==========================================================
# Password Hashing Configuration
# ==========================================================

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# ==========================================================
# Password Utilities
# ==========================================================

def _truncate_password(password: str) -> str:
    """
    Truncate password to 72 bytes to respect bcrypt limit.

    bcrypt silently truncates passwords beyond 72 bytes but
    some versions of passlib raise an error. We truncate
    explicitly to avoid any issue.

    Args:
        password (str): Plain password.

    Returns:
        str: Password safe for bcrypt (max 72 bytes).
    """
    encoded = password.encode("utf-8")
    if len(encoded) > 72:
        encoded = encoded[:72]
    return encoded.decode("utf-8", errors="ignore")


def hash_password(password: str) -> str:
    """
    Hash a plain text password using bcrypt.

    Args:
        password (str): Plain password.

    Returns:
        str: Hashed password.
    """
    return pwd_context.hash(_truncate_password(password))


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    """
    Verify a plain password against its hashed version.

    Args:
        plain_password (str): User password.
        hashed_password (str): Password stored in database.

    Returns:
        bool: True if passwords match.
    """
    return pwd_context.verify(
        _truncate_password(plain_password),
        hashed_password
    )


# ==========================================================
# JWT Utilities
# ==========================================================

def create_access_token(
    data: dict[str, Any]
) -> str:
    """
    Generate a JWT access token.

    Args:
        data (dict): Payload to encode.

    Returns:
        str: JWT token.
    """

    payload = data.copy()

    expire = datetime.now(UTC) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload.update(
        {
            "exp": expire
        }
    )

    access_token = jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    return access_token


def decode_access_token(
    token: str
) -> dict[str, Any]:
    """
    Decode and validate a JWT access token.

    Args:
        token (str): JWT token.

    Returns:
        dict: Decoded payload.

    Raises:
        JWTError: If token is invalid or expired.
    """

    payload = jwt.decode(
        token,
        settings.SECRET_KEY,
        algorithms=[settings.ALGORITHM]
    )

    return payload


# ==========================================================
# JWT Payload Helpers
# ==========================================================

def extract_user_id(
    payload: dict[str, Any]
) -> int:
    """
    Extract user id from JWT payload.

    Args:
        payload (dict): JWT payload.

    Returns:
        int: User ID.

    Raises:
        ValueError: If user id is missing.
    """

    user_id = payload.get("sub")

    if user_id is None:
        raise ValueError("User ID not found in token.")

    return int(user_id)