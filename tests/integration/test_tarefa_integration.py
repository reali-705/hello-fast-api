"""Módulo de testes de integração para o modelo Tarefa."""

import pytest

from hello_fast_api.models.usuario import Usuario as UsuarioModel
from hello_fast_api.models.tarefa import Tarefa as TarefaModel
from hello_fast_api.models.enums import TarefaStatus


@pytest.mark.integration
def test_criar_tarefa_relacionada_a_usuario(sessao):
    """Teste de integração para criar uma tarefa relacionada a um usuário."""

    # Cria um usuário de teste
    usuario_teste = UsuarioModel(
        username="usuario_teste", email="usuario.teste@exemplo.com", password="teste123"
    )

    sessao.add(usuario_teste)
    sessao.commit()
    sessao.refresh(usuario_teste)

    tarefa = TarefaModel(
        titulo="Tarefa de Teste",
        descricao="Descrição da tarefa de teste",
        status=TarefaStatus.PENDENTE,
        usuario_id=usuario_teste.id,
    )

    sessao.add(tarefa)
    sessao.commit()
    sessao.refresh(tarefa)

    assert tarefa.id is not None
    assert tarefa.usuario_id == usuario_teste.id
    assert tarefa.status == TarefaStatus.PENDENTE
    assert tarefa.usuario.username == "usuario_teste"
