"""Módulo de configuração do modelo Tarefa usando SQLAlchemy."""

from sqlalchemy import Column, Integer, String, ForeignKey, Enum as SqlEnum
from sqlalchemy.orm import relationship

from hello_fast_api.database import Base
from hello_fast_api.models.enums import TarefaStatus


class Tarefa(Base):
    """Classe que representa o modelo Tarefa no banco de dados."""

    __tablename__ = "tarefas"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    descricao = Column(String, nullable=True)
    status = Column(SqlEnum(TarefaStatus), default=TarefaStatus.PENDENTE)

    # Relacionamento com o modelo Usuario
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    usuario = relationship("Usuario", back_populates="tarefas")
