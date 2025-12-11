"""Módulo de testes de integração para funcionalidades relacionadas ao usuário."""

import pytest
from sqlalchemy import select
from hello_fast_api.models.usuario import Usuario


@pytest.mark.integration
def test_criar_usuario_no_db(sessao):
    """Teste de integração que cria um usuário e verifica sua persistência no banco de dados."""
    novo_usuario = Usuario(
        username="dev_test", email="dev_test@example.com", password="securepassword"
    )

    sessao.add(novo_usuario)
    sessao.commit()
    sessao.refresh(novo_usuario)

    assert novo_usuario.id is not None
    assert isinstance(novo_usuario.id, int)
    assert novo_usuario.username == "dev_test"

    usuario_db = sessao.scalar(select(Usuario).where(Usuario.username == "dev_test"))
    assert usuario_db is not None
    assert usuario_db.username == "dev_test"
    assert usuario_db.email == "dev_test@example.com"
