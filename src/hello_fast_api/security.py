"""Módulo de segurança para hashing e verificação de senhas."""

from typing import Annotated
from datetime import datetime, timedelta, timezone

import bcrypt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jwt import encode, decode, PyJWTError
from sqlalchemy.orm import Session
from sqlalchemy import select

from hello_fast_api.config import settings
from hello_fast_api.database import get_db
from hello_fast_api.models.usuario import Usuario as UsuarioModel
from hello_fast_api.schemas.token import TokenData

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")


def get_password_hash(senha: str) -> str:
    """Gera o hash da senha fornecida."""
    hash_senha = bcrypt.hashpw(senha.encode("utf-8"), bcrypt.gensalt())
    return hash_senha.decode("utf-8")


def verify_password(senha: str, hash_senha: str) -> bool:
    """Verifica se a senha corresponde ao hash fornecido."""
    return bcrypt.checkpw(senha.encode("utf-8"), hash_senha.encode("utf-8"))


def create_access_token(data: dict) -> str:
    """Cria um JSON Web Token (JWT) com tempo de expiração."""
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.EXPIRATION_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM,
    )
    return encoded_jwt


def get_permissao_usuario(
    token: Annotated[str, Depends(oauth2_scheme)], db: Session = Depends(get_db)
) -> UsuarioModel:
    """
    Obtém o usuário autenticado com base no token JWT fornecido.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Não foi possível validar as credenciais.",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
        token_data = TokenData(email=email)

    except PyJWTError as e:
        raise credentials_exception from e

    usuario = db.scalar(
        select(UsuarioModel).where(UsuarioModel.email == token_data.email)
    )

    if usuario is None:
        raise credentials_exception

    return usuario
