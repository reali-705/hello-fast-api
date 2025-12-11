"""Módulo de teste da API para autenticação."""

import pytest

from hello_fast_api.models.usuario import Usuario as UsuarioModel
from hello_fast_api.security import get_password_hash


@pytest.mark.api
def test_login_usuario_rota(cliente, sessao):
    """Testa a criação de um usuário via rota da API."""
    data = {
        # OAuth2PasswordRequestForm usa 'username' para o email
        "username": "auth_tester@example.com",
        "password": "secure_password",
    }

    # Dados que enviaremos para a API
    usuario = UsuarioModel(
        username="auth_tester",
        email=data["username"],
        password=get_password_hash(data["password"]),
    )

    sessao.add(usuario)
    sessao.commit()

    response = cliente.post("/auth/token", data=data)

    assert response.status_code == 200
    token_data = response.json()
    assert "access_token" in token_data
    assert token_data["token_type"] == "bearer"


@pytest.mark.api
def test_login_usuario_invalido_rota(cliente, sessao):
    """Testa o login com credenciais inválidas via rota da API."""
    data = {
        # OAuth2PasswordRequestForm usa 'username' para o email
        "username": "auth_tester@example.com",
        "password": "worng_password",
    }

    usuario = UsuarioModel(
        username="auth_tester",
        email=data["username"],
        password=get_password_hash("secure_password"),
    )

    sessao.add(usuario)
    sessao.commit()

    response = cliente.post("/auth/token", data=data)

    assert response.status_code == 400
