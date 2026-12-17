# app/main.py
# Ponto de entrada da API — FastAPI.
#
# Como executar:
#   uvicorn app.main:app --reload
#
# Documentacao automatica:
#   http://localhost:8000/docs (Swagger UI)
#   http://localhost:8000/redoc (ReDoc)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import engine, Base
from app.routers import imoveis

# Criar tabelas no banco (se nao existirem)
Base.metadata.create_all(bind=engine)

# ── Criar aplicacao FastAPI ────────────────────────────────────────────
app = FastAPI(
    title="API de Cadastro de Imoveis",
    description="""
    API REST para cadastro e gestao de imoveis.

    **Funcionalidades:**
    - Criar imovel (POST)
    - Listar imoveis com filtros e paginacao (GET)
    - Buscar imovel por id (GET)
    - Atualizar imovel (PUT)
    - Remover imovel (DELETE)

    **Validacoes automaticas:**
    - preco > 0
    - tipo em: casa, apartamento, terreno, comercial
    - quartos >= 0
    - metragem > 0
    """,
    version="1.0.0",
    contact={
        "name": "Bruno Gabriel Schuster Zarth",
        "url": "https://github.com/zarth12",
        "email": "z12zarth@gmail.com",
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
)

# ── CORS (permite chamadas de outros dominios) ─────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em producao, restrinja aos dominios permitidos
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Registrar rotas ────────────────────────────────────────────────────
app.include_router(imoveis.router)


# ── Rota raiz ──────────────────────────────────────────────────────────
@app.get("/")
def raiz():
    """Informacoes basicas da API."""
    return {
        "nome": "API de Cadastro de Imoveis",
        "versao": "1.0.0",
        "documentacao": "/docs",
        "endpoints": {
            "GET /imoveis": "Lista imoveis com filtros",
            "POST /imoveis": "Cria um novo imovel",
            "GET /imoveis/{id}": "Busca imovel por id",
            "PUT /imoveis/{id}": "Atualiza imovel",
            "DELETE /imoveis/{id}": "Remove imovel",
        },
    }
