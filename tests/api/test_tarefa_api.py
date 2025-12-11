"""Módulo de testes para a API de Tarefas."""

import pytest

from hello_fast_api.models.enums import TarefaStatus


@pytest.mark.api
def test_criar_tarefa(cliente, token_hearder):
    """Testa a criação de uma nova tarefa via API."""
    dados_tarefa = {
        "titulo": "Teste de Tarefa",
        "descricao": "Descrição da tarefa de teste",
        "status": TarefaStatus.PENDENTE,
    }

    resposta = cliente.post("/tasks/", json=dados_tarefa, headers=token_hearder)

    assert resposta.status_code == 201

    dados_resposta = resposta.json()
    assert dados_resposta["titulo"] == dados_tarefa["titulo"]
    assert dados_resposta["descricao"] == dados_tarefa["descricao"]
    assert dados_resposta["status"] == dados_tarefa["status"]


@pytest.mark.api
def test_obter_tarefas(cliente, token_hearder):
    """Testa a obtenção da lista de tarefas via API."""
    tarefas = [
        {
            "titulo": "Tarefa 1",
            "descricao": "Descrição 1",
            "status": TarefaStatus.PENDENTE,
        },
        {
            "titulo": "Tarefa 2",
            "descricao": "Descrição 2",
            "status": TarefaStatus.CONCLUIDA,
        },
    ]
    for tarefa in tarefas:
        cliente.post("/tasks/", json=tarefa, headers=token_hearder)

    resposta = cliente.get("/tasks/", headers=token_hearder)

    assert resposta.status_code == 200

    dados_resposta = resposta.json()

    assert len(dados_resposta) == len(tarefas)
    for tarefa, resposta_tarefa in zip(tarefas, dados_resposta):
        assert resposta_tarefa["titulo"] == tarefa["titulo"]
        assert resposta_tarefa["descricao"] == tarefa["descricao"]
        assert resposta_tarefa["status"] == tarefa["status"]


@pytest.mark.api
def test_deletar_tarefa(cliente, token_hearder):
    """Testa a exclusão de uma tarefa via API."""
    tarefa_teste = {
        "titulo": "Tarefa a ser apagada",
        "descricao": "Descrição da tarefa a ser apagada",
        "status": TarefaStatus.PENDENTE,
    }

    resposta_tarefa_criada = cliente.post(
        "/tasks/", json=tarefa_teste, headers=token_hearder
    )
    id_tarefa = resposta_tarefa_criada.json()["id"]

    resposta_tarefa_deletada = cliente.delete(
        f"/tasks/{id_tarefa}/", headers=token_hearder
    )

    assert resposta_tarefa_deletada.status_code == 204

    resposta_verificacao = cliente.get("/tasks/", headers=token_hearder)

    assert resposta_verificacao.status_code == 200
    assert len(resposta_verificacao.json()) == 0


@pytest.mark.api
def test_deletar_tarefa_outro_usuario(cliente, token_hearder, token_hearder2):
    """Testa que um usuário não pode deletar a tarefa de outro usuário."""

    tarefa_teste = {
        "titulo": "Tarefa de outro usuário",
        "descricao": "Descrição da tarefa de outro usuário",
        "status": TarefaStatus.PENDENTE,
    }

    # Cria a tarefa com o segundo usuário
    resposta_tarefa_criada = cliente.post(
        "/tasks/", json=tarefa_teste, headers=token_hearder2
    )

    id_tarefa_teste = resposta_tarefa_criada.json()["id"]

    resposta_tarefa_deletada = cliente.delete(
        f"/tasks/{id_tarefa_teste}/", headers=token_hearder
    )
    assert resposta_tarefa_deletada.status_code == 404


@pytest.mark.api
def test_alterar_tarefa_parcialmente(cliente, token_hearder):
    """Testa que a alteração parcial de uma tarefa não é permitida."""
    tarefa_teste = {
        "titulo": "Tarefa para alteração parcial",
        "descricao": "Descrição da tarefa para alteração parcial",
        "status": TarefaStatus.PENDENTE,
    }

    resposta_tarefa_criada = cliente.post(
        "/tasks/", json=tarefa_teste, headers=token_hearder
    )
    id_tarefa = resposta_tarefa_criada.json()["id"]

    dados_alteracao = {
        "descricao": "Descrição alterada parcialmente",
        "status": TarefaStatus.CONCLUIDA,
    }

    resposta_alteracao = cliente.patch(
        f"/tasks/{id_tarefa}/", json=dados_alteracao, headers=token_hearder
    )

    assert resposta_alteracao.status_code == 200

    dados_resposta = resposta_alteracao.json()
    assert dados_resposta["titulo"] == tarefa_teste["titulo"]
    assert dados_resposta["descricao"] == dados_alteracao["descricao"]
    assert dados_resposta["status"] == dados_alteracao["status"]


@pytest.mark.api
def test_listar_tarefas_com_filtro(cliente, token_hearder):
    """Testa a listagem de tarefas com filtro por status."""
    tarefas = [
        {"titulo": "T1", "status": TarefaStatus.PENDENTE},
        {"titulo": "T2", "status": TarefaStatus.CONCLUIDA},
        {"titulo": "T3", "status": TarefaStatus.PENDENTE},
        {"titulo": "T4", "status": TarefaStatus.CONCLUIDA},
        {"titulo": "T5", "status": TarefaStatus.PENDENTE},
    ]

    for tarefa in tarefas:
        cliente.post("/tasks/", json=tarefa, headers=token_hearder)

    resposta_filtro = cliente.get(
        f"/tasks/?status={TarefaStatus.PENDENTE.value}", headers=token_hearder
    )

    assert resposta_filtro.status_code == 200

    dados_filtro = resposta_filtro.json()
    assert len(dados_filtro) == 3

    for tarefa in dados_filtro:
        assert tarefa["status"] == TarefaStatus.PENDENTE
        assert tarefa["titulo"] in ["T1", "T3", "T5"]
        assert tarefa["titulo"] not in ["T2", "T4"]
