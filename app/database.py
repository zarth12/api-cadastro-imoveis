# app/database.py
# Configuracao da conexao com o banco de dados SQLite.
#
# O SQLite nao precisa de instalacao separada — ele cria um arquivo
# .db automaticamente na primeira execucao.

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Caminho do arquivo do banco de dados
DATABASE_URL = "sqlite:///./imoveis.db"

# Cria o engine (conexao) com o banco
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # Necessario para SQLite
)

# Sessao para interagir com o banco
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base para criar as tabelas (models herdam desta base)
Base = declarative_base()


def get_db():
    """
    Dependencia que fornece uma sessao do banco para cada requisicao.
    Fecha a sessao automaticamente ao final.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
