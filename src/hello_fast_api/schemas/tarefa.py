"""Módulo de regras esquemas Pydantic para o modelo Tarefa."""

from typing import Optional

from pydantic import BaseModel, ConfigDict

from hello_fast_api.models.enums import TarefaStatus


class TarefaBase(BaseModel):
    """Esquema base para Tarefa com campos comuns."""

    titulo: str
    descricao: Optional[str] = None
    status: Optional[TarefaStatus] = TarefaStatus.PENDENTE


class TarefaCreate(TarefaBase):
    """Esquema para criação de Tarefa."""


class TarefaPublic(TarefaBase):
    """Esquema público para Tarefa, usado em respostas da API."""

    id: int
    usuario_id: int

    model_config = ConfigDict(from_attributes=True)


class TarefaUpdate(BaseModel):
    """Esquema para atualização de Tarefa com campos opcionais."""

    titulo: Optional[str] = None
    descricao: Optional[str] = None
    status: Optional[TarefaStatus] = None
