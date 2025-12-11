"""Módulo da estrutura do Token."""

from pydantic import BaseModel


class Token(BaseModel):
    """Esquema Pydantic para o Token JWT."""

    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Esquema Pydantic para os dados contidos no Token JWT."""

    email: str | None = None
