"""Módulo principal da aplicação FastAPI."""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from hello_fast_api.config import settings
from hello_fast_api.routes import usuario, auth, tarefa
from hello_fast_api.database import Base, engine


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """
    Função executada antes da API começar a receber requisições.
    Serve para criar as tabelas no banco de dados real.
    """
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.TITLE,
    description=settings.DESCRIPTION,
    version=settings.VERSION,
    lifespan=lifespan,
)

app.include_router(usuario.router)
app.include_router(auth.router)
app.include_router(tarefa.router)


@app.get("/")
def read_root():
    """Rota raiz que retorna uma mensagem de boas-vindas."""
    return {"message": "Bem-vindo ao Hello Fast API!"}
