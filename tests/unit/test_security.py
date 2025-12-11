"""Módulo de testes unitários para funcionalidades de segurança."""

import pytest
from jwt import decode

from hello_fast_api.config import settings
from hello_fast_api.security import (
    get_password_hash,
    verify_password,
    create_access_token,
)


@pytest.mark.unit
def test_hash_senha():
    """Testa a função de hash de senha."""
    senha = "minha_senha_secreta"
    hash_senha = get_password_hash(senha)

    # 1. O hash deve ser diferente da senha original
    assert hash_senha != senha

    # 2. O hash deve ser uma string
    assert isinstance(hash_senha, str)

    # 3. O hash do Bcrypt geralmente começa com $2b$
    assert hash_senha.startswith("$2b$")


@pytest.mark.unit
def test_verificar_senha_correta():
    """Testa a verificação de senha correta."""
    senha = "senha_123"
    hash_senha = get_password_hash(senha)

    # A verificação deve dar True
    assert verify_password(senha, hash_senha)


@pytest.mark.unit
def test_verificar_senha_errada():
    """Testa a verificação de senha errada."""
    senha = "senha_123"
    hash_senha = get_password_hash(senha)

    # A verificação deve dar False para senha errada
    assert not verify_password("senha_errada", hash_senha)


@pytest.mark.unit
def test_criar_token_jwt():
    """Testa a criação de token JWT."""
    data = {"sub": "usuario@teste.com"}
    token = create_access_token(data)
    decoded = decode(
        token,
        settings.SECRET_KEY,
        algorithms=[settings.ALGORITHM],
    )

    assert decoded["sub"] == data["sub"]
    assert "exp" in decoded  # Verifica se o campo de expiração está presente
