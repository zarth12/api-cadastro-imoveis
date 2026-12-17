# Changelog

## [1.0.0] - 2026-12-17

### Adicionado
- API REST completa com FastAPI
- Endpoints: POST, GET, GET/{id}, PUT, DELETE
- Validação automática com Pydantic
- Banco de dados SQLite com SQLAlchemy ORM
- Filtros: tipo, preco_min, preco_max
- Paginação: page e page_size (max 100)
- Documentação automática (Swagger UI + ReDoc)
- CORS configurado
- Tratamento de erros 404 e 422
- Estrutura modular (routers, models, schemas, database)
