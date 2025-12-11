"""Módulo de esquemas Pydantic para o usuário."""

from datetime import datetime

from pydantic import BaseModel, EmailStr, ConfigDict


class BaseUsuario(BaseModel):
    """Esquema Pydantic para representar um usuário."""

    username: str
    email: EmailStr


class CreateUsuario(BaseUsuario):
    """Esquema Pydantic para criação de usuário, incluindo senha."""

    password: str


class PublicUsuario(BaseUsuario):
    """Esquema Pydantic para representar um usuário público, sem senha."""

    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
