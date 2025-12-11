"""Módulo de configuração do banco de dados usando SQLAlchemy."""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from hello_fast_api.database import Base


class Usuario(Base):
    """Modelo de usuário representando a tabela 'usuarios' no banco de dados."""

    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, nullable=False)
    email = Column(String, nullable=False)
    password = Column(String, nullable=False)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),  # pylint: disable=not-callable
        nullable=False,
    )

    # Relacionamento com o modelo Tarefa
    tarefas = relationship(
        "Tarefa", back_populates="usuario", cascade="all, delete-orphan"
    )
