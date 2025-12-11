"""
Módulo de configuração para os testes.

Este arquivo contém as fixtures do pytest que configuram o ambiente de teste,
incluindo banco de dados de teste e cliente HTTP para testar a API.
"""

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from hello_fast_api.main import app
from hello_fast_api.database import Base, get_db
from hello_fast_api.config import settings
from hello_fast_api.security import create_access_token
from hello_fast_api.models.usuario import Usuario as UsuarioModel


# Cria o engine do banco de dados de teste
engine = create_engine(
    url=settings.DATABASE_URL_TEST,
    connect_args={"check_same_thread": False}
    if "sqlite" in settings.DATABASE_URL_TEST
    else {},
    pool_pre_ping=True,
)

# Cria uma fábrica de sessões para o banco de dados de teste
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="session", autouse=True)
def setup_database():
    """
    Configura o banco de dados de teste uma vez por sessão.

    Esta fixture é executada automaticamente (autouse=True) antes de todos os testes
    e cria todas as tabelas do banco de dados. Após todos os testes, remove as tabelas.

    Yields:
        None: Pausa a execução durante os testes e depois limpa o banco.
    """
    # Cria todas as tabelas definidas nos models
    Base.metadata.create_all(bind=engine)
    yield
    # Remove todas as tabelas após os testes
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def sessao():
    """
    Cria uma sessão isolada dentro de uma transação.
    Ao final do teste, faz ROLLBACK para deixar o banco limpo.
    """
    connection = engine.connect()
    transaction = connection.begin()

    session = TestingSessionLocal(bind=connection)
    yield session
    session.close()

    transaction.rollback()
    connection.close()


@pytest.fixture(scope="function")
def cliente(sessao):  # pylint: disable=redefined-outer-name
    """
    Cliente HTTP que usa a mesma sessão isolada do teste.
    """

    def override_get_db():
        yield sessao

    # Substitui a dependência original pela versão de teste
    app.dependency_overrides[get_db] = override_get_db

    # Cria e retorna o cliente de teste
    with TestClient(app) as c:
        yield c

    # Limpa as substituições de dependências após o teste
    app.dependency_overrides.clear()


@pytest.fixture
def usuario_test(sessao):  # pylint: disable=redefined-outer-name
    """Cria um usuário padrão para testes e retorna o objeto do banco."""
    usuario = UsuarioModel(
        username="UserTest", email="user.test@example.com", password="SecurePass123"
    )

    sessao.add(usuario)
    sessao.commit()
    sessao.refresh(usuario)

    return usuario


@pytest.fixture
def usuario_test2(sessao):  # pylint: disable=redefined-outer-name
    """Cria um usuário padrão para testes e retorna o objeto do banco."""
    usuario = UsuarioModel(
        username="UserTest2", email="user2.test@example.com", password="SecurePass123"
    )

    sessao.add(usuario)
    sessao.commit()
    sessao.refresh(usuario)

    return usuario


@pytest.fixture
def token_hearder(usuario_test):  # pylint: disable=redefined-outer-name
    """Gera um token de autenticação para o usuário de teste."""

    token = create_access_token({"sub": usuario_test.email})
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def token_hearder2(usuario_test2):  # pylint: disable=redefined-outer-name
    """Gera um token de autenticação para o usuário de teste."""

    token = create_access_token({"sub": usuario_test2.email})
    return {"Authorization": f"Bearer {token}"}
