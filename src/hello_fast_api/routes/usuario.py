"""Módulo de rotas de usuário."""

from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy import select

from hello_fast_api.database import get_db
from hello_fast_api.security import get_password_hash, get_permissao_usuario
from hello_fast_api.models.usuario import Usuario as UsuarioModel
from hello_fast_api.schemas.usuario import CreateUsuario, PublicUsuario

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=PublicUsuario)
def criar_usuario(
    usuario: CreateUsuario,
    db: Session = Depends(get_db),
) -> PublicUsuario:
    """Rota para criar um novo usuário."""
    usuario_db = db.scalar(
        select(UsuarioModel).where(UsuarioModel.email == usuario.email)
    )
    if usuario_db:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email já cadastrado.",
        )

    novo_usuario = UsuarioModel(
        username=usuario.username,
        email=usuario.email,
        password=get_password_hash(usuario.password),  # Em produção, hash a senha!
    )

    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)

    return novo_usuario


@router.get("/me", response_model=PublicUsuario)
def obter_dados_usuario_me(
    usuario: UsuarioModel = Depends(get_permissao_usuario),
) -> PublicUsuario:
    """Rota para obter os dados do usuário autenticado."""
    return usuario
