"""Módulo de exemplos de testes usando os marcadores."""

import pytest
from sqlalchemy import text


@pytest.mark.unit
def test_soma_simples():
    """Exemplo de teste unitário simples."""
    assert 1 + 1 == 2


@pytest.mark.integration
def test_conexao_banco(sessao):
    """Exemplo de teste de integração que verifica a conexão com o banco de dados."""
    # Tenta executar um comando SQL simples direto via SQLAlchemy
    result = sessao.execute(text("SELECT 1")).scalar()
    assert result == 1


@pytest.mark.api
def test_rota_raiz(cliente):
    """'Exemplo de teste de API que verifica a rota raiz '/'."""
    response = cliente.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Bem-vindo ao Hello Fast API!"
    }  # Ajuste conforme sua rota real


@pytest.mark.contract
def test_swagger_ui_disponivel(cliente):
    """Exemplo de teste de contrato que verifica se a documentação Swagger está disponível."""
    response = cliente.get("/docs")
    assert response.status_code == 200
