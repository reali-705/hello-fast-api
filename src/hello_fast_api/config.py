"""
Módulo de configuração da aplicação.

Este módulo gerencia as configurações da aplicação usando Pydantic Settings,
carregando variáveis de ambiente do arquivo .env de forma segura e validada.
"""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """
    Classe de configurações da aplicação.

    Carrega e valida as variáveis de ambiente necessárias para a aplicação.
    Usa Pydantic para garantir que todas as configurações obrigatórias estejam
    presentes e tenham os tipos corretos.

    Attributes:
        DATABASE_URL: URL de conexão com o banco de dados de produção.
        DATABASE_URL_TEST: URL de conexão com o banco de dados de teste.
        TITLE: Título da API exibido na documentação.
        DESCRIPTION: Descrição da API exibida na documentação.
        VERSION: Versão atual da API.
    """

    # Configurações do banco de dados
    DATABASE_URL: str
    DATABASE_URL_TEST: str

    # Configurações de segurança
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    EXPIRATION_MINUTES: int = 30

    # Configurações do FastAPI
    TITLE: str = "Hello Fast API"
    DESCRIPTION: str = "Uma API simples construída com FastAPI."
    VERSION: str = "0.1.0"

    # Configuração do Pydantic para carregar variáveis de ambiente
    model_config = SettingsConfigDict(
        env_file=".env",  # Arquivo de onde carregar as variáveis
        env_file_encoding="utf-8",  # Codificação do arquivo
        extra="ignore",  # Ignora variáveis extras não definidas
    )


# Instância global das configurações (carregada uma vez ao importar o módulo)
settings = Settings()
