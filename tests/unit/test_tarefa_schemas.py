"""Módulo de testes unitários para os schemas do modelo Tarefa."""

import pytest
from pydantic import ValidationError

from hello_fast_api.schemas.tarefa import TarefaCreate, TarefaPublic
from hello_fast_api.models.enums import TarefaStatus


@pytest.mark.unit
def test_tarefa_crate_valido():
    """Testa a criação válida de uma TarefaCreate."""
    dados = {
        "titulo": "Testar API",
        "descricao": "Escrever testes para a API",
        "status": TarefaStatus.PENDENTE,
    }
    tarefa = TarefaCreate(**dados)
    assert tarefa.titulo == dados["titulo"]
    assert tarefa.descricao == dados["descricao"]
    assert tarefa.status == dados["status"]


@pytest.mark.unit
def test_tarefa_create_sem_campo_obrigatorio():
    """Testa a criação de TarefaCreate sem o campo obrigatório 'titulo'."""
    dados = {
        "descricao": "Escrever testes para a API",
        "status": TarefaStatus.PENDENTE,
    }

    with pytest.raises(ValidationError) as exc_info:
        TarefaCreate(**dados)

    assert "titulo" in str(exc_info.value)


@pytest.mark.unit
def test_tarefa_estrutura_publica():
    """Testa a estrutura pública de TarefaCreate."""

    class TarefaExemplo:
        """Classe exemplo simulando um objeto Tarefa do banco de dados."""

        id = 1
        titulo = "Tarefa Exemplo"
        descricao = "Descrição da tarefa exemplo"
        status = TarefaStatus.CONCLUIDA
        usuario_id = 11

    tarefa_publica = TarefaPublic.model_validate(TarefaExemplo())

    # Verifica se os campos públicos estão presentes
    assert tarefa_publica.id == 1
    assert tarefa_publica.usuario_id == 11
    assert tarefa_publica.titulo == "Tarefa Exemplo"
    assert tarefa_publica.descricao == "Descrição da tarefa exemplo"
    assert tarefa_publica.status == TarefaStatus.CONCLUIDA
