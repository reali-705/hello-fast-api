"""Módulo de rotas de autenticação."""

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import select

from hello_fast_api.database import get_db
from hello_fast_api.models.usuario import Usuario as UsuarioModel
from hello_fast_api.schemas.token import Token
from hello_fast_api.security import verify_password, create_access_token


router = APIRouter(prefix="/auth", tags=["Auth"])


@router.post("/token", response_model=Token)
def login_token_usuario(
    from_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
) -> Token:
    """Rota para login de usuário e obtenção de token JWT."""
    usuario_db = db.scalar(
        select(UsuarioModel).where(UsuarioModel.email == from_data.username)
    )

    if not usuario_db or not verify_password(from_data.password, usuario_db.password):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email ou senha inválidos.",
        )

    access_token = create_access_token(data={"sub": usuario_db.email})

    return {"access_token": access_token, "token_type": "bearer"}
