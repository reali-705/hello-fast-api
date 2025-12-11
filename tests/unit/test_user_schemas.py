"""Módulo de testes unitários para os esquemas Pydantic de usuário."""

import pytest
from pydantic import ValidationError
from hello_fast_api.schemas.usuario import PublicUsuario, CreateUsuario


@pytest.mark.unit
def test_schema_usuario_valido():
    """Testa se dados corretos criam o objeto sem erro"""
    dados = {
        "username": "usuario_teste",
        "email": "teste@valido.com",
        "password": "senha_forte_123",
    }
    usuario = CreateUsuario(**dados)
    assert usuario.email == "teste@valido.com"


@pytest.mark.unit
def test_schema_usuario_email_invalido():
    """Testa se email errado levanta erro de validação"""
    dados = {
        "username": "usuario_teste",
        "email": "email-sem-arroba",  # Inválido
        "password": "senha",
    }

    # O pytest deve capturar o erro. Se NÃO der erro, o teste falha.
    with pytest.raises(ValidationError):
        CreateUsuario(**dados)


@pytest.mark.unit
def test_schema_usuario_public_esconde_senha():
    """
    Simula um objeto vindo do banco (que tem senha)
    Mas converte para o Schema Público (que não deve ter senha)
    """
    usuario_db = {
        "id": 1,
        "username": "admin",
        "email": "admin@teste.com",
        "password": "senha_super_secreta",  # Campo perigoso
        "created_at": "2024-01-01T00:00:00",
    }

    # Converte para o schema público
    usuario_publico = PublicUsuario(**usuario_db)

    # Verifica se os dados seguros estão lá
    assert usuario_publico.email == "admin@teste.com"

    # Verifica se a senha NÃO existe no objeto público
    assert not hasattr(usuario_publico, "password")
