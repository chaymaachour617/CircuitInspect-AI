from pydantic import BaseModel, EmailStr


# ======================================================
# Login Request
# ======================================================

class LoginRequest(BaseModel):
    email: EmailStr
    password: str


# ======================================================
# JWT Response
# ======================================================

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ======================================================
# Token Payload
# ======================================================

class TokenData(BaseModel):
    user_id: int
    email: EmailStr
    role: str