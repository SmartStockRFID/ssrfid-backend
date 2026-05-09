import datetime
from enum import StrEnum

from pydantic import BaseModel


class RoleEnum(StrEnum):
    admin = "admin"
    stockist = "stockist"


class UsuarioBase(BaseModel):
    username: str
    role: RoleEnum


class UsuarioCreate(BaseModel):
    username: str
    password: str
    role: RoleEnum


class UsuarioOut(UsuarioBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True


class RefreshTokenRequest(BaseModel):
    refresh_token: str


class TokenResponse(BaseModel):
    """Schema para resposta de login e refresh token."""

    access_token: str
    refresh_token: str
    access_expire: datetime.datetime
    refresh_expire: datetime.datetime


class LoginResponse(TokenResponse):
    """Schema para resposta de login com refresh token."""

    user: UsuarioOut


class TokenVerifyResponse(BaseModel):
    """Schema para resposta de verificação de token."""

    valid: bool
    username: str
    role: RoleEnum
    is_active: bool
