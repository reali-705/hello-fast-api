"""Módulo de testes da API para operações relacionadas ao usuário."""

import pytest
from sqlalchemy import select

from hello_fast_api.models.usuario import Usuario as UsuarioModel
from hello_fast_api.security import get_password_hash, create_access_token


@pytest.mark.api
def test_criar_usuario_rota(cliente, sessao):
    """Testa a criação de um usuário via rota da API."""
    # Dados que enviaremos para a API
    payload = {
        "username": "api_tester",
        "email": "api@teste.com",
        "password": "123_mudar",
    }

    # Faz o POST na rota (que ainda vamos criar)
    response = cliente.post("/users/", json=payload)

    # Verifica se criou com sucesso (201 Created)
    assert response.status_code == 201

    usuario_db = sessao.execute(
        select(UsuarioModel).where(UsuarioModel.email == payload["email"])
    ).scalar_one()

    data = response.json()

    assert "password" not in data  # A senha não deve ser retornada na resposta!

    assert usuario_db.password != payload["password"]  # A senha deve estar hasheada!
    assert usuario_db.password.startswith("$2b$")  # Verifica se é hash do Bcrypt
    assert usuario_db.username == payload["username"]


@pytest.mark.api
def test_obter_dados_usuario_token_rota(cliente, sessao):
    """Testa a obtenção dos dados de um usuário via rota da API."""
    # Primeiro, cria um usuário diretamente no banco
    usuario = UsuarioModel(
        username="api_tester",
        email="test_api@teste.com",
        password=get_password_hash("password_exemplo"),
    )

    sessao.add(usuario)
    sessao.commit()

    token = create_access_token({"sub": usuario.email})

    hearders = {"Authorization": f"Bearer {token}"}
    response = cliente.get("/users/me", headers=hearders)

    assert response.status_code == 200
    assert response.json()["email"] == usuario.email
    assert response.json()["username"] == usuario.username
    assert "password" not in response.json()


@pytest.mark.api
def test_obter_dados_usuario_sem_token_rota(cliente):
    """Testa a obtenção dos dados de um usuário sem fornecer token via rota da API."""
    response = cliente.get("/users/me")
    assert response.status_code == 401
