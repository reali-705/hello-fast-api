"""Módulo de enums para a aplicação."""

from enum import Enum


class TarefaStatus(str, Enum):
    """Enumeração para os status de uma tarefa."""

    PENDENTE = "Pendente"
    EM_ANDAMENTO = "Em Andamento"
    CONCLUIDA = "Concluída"
