from pydantic import BaseModel, EmailStr
from app.schemas.base_schemas import BaseSchema


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: int | None = None


class UserLogin(BaseModel):
    email: EmailStr
    password: str
    mfa_code: str | None = None


class UserRegister(BaseModel):
    email: EmailStr
    password: str
    full_name: str
    role: str = "doctor"


class RefreshTokenRequest(BaseModel):
    refresh_token: str


class MFAVerify(BaseModel):
    code: str

