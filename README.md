# API de Cadastro de Imóveis

API REST para cadastro e gestão de imóveis, construída com **FastAPI** e **SQLite**.

## Sobre o projeto

API completa com operações CRUD (Criar, Ler, Atualizar, Remover) para gerenciar imóveis: endereço, tipo, preço, quartos e metragem. Inclui validação automática de dados, filtros, paginação e documentação interativa.

## Demonstração

![Documentação Swagger](prints/swagger.png)
*Interface interativa do Swagger UI em `/docs`*

## Como rodar

```bash
# 1. Clonar o repositório
git clone https://github.com/zarth12/api-cadastro-imoveis.git
cd api-cadastro-imoveis

# 2. Criar ambiente virtual
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Executar o servidor
uvicorn app.main:app --reload
```

A API estará disponível em `http://localhost:8000`.

## Documentação automática

| Interface | URL |
|-----------|-----|
| Swagger UI | http://localhost:8000/docs |
| ReDoc | http://localhost:8000/redoc |

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| `POST` | `/imoveis` | Cria um novo imóvel |
| `GET` | `/imoveis` | Lista imóveis (com filtros e paginação) |
| `GET` | `/imoveis/{id}` | Busca imóvel por ID |
| `PUT` | `/imoveis/{id}` | Atualiza um imóvel |
| `DELETE` | `/imoveis/{id}` | Remove um imóvel |

### Exemplo de uso

```bash
# Criar imóvel
curl -X POST http://localhost:8000/imoveis \
  -H "Content-Type: application/json" \
  -d '{"endereco": "Rua das Flores, 123", "tipo": "casa", "preco": 250000, "quartos": 3, "metragem": 120}'

# Listar com filtro
curl "http://localhost:8000/imoveis?tipo=casa&preco_min=100000&preco_max=300000"

# Buscar por ID
curl http://localhost:8000/imoveis/1
```

## Estrutura do projeto

```
api-cadastro-imoveis/
├── app/
│   ├── __init__.py
│   ├── main.py              # Ponto de entrada FastAPI
│   ├── database.py          # Conexão com SQLite
│   ├── models.py            # Modelo da tabela (SQLAlchemy)
│   ├── schemas.py           # Validação de dados (Pydantic)
│   └── routers/
│       ├── __init__.py
│       └── imoveis.py       # Endpoints CRUD
├── requirements.txt
├── .gitignore
└── README.md
```

## Validações

- **preço**: deve ser maior que zero
- **tipo**: deve ser `casa`, `apartamento`, `terreno` ou `comercial`
- **quartos**: mínimo 0
- **metragem**: deve ser maior que zero
- **endereço**: mínimo 5 caracteres

## Tecnologias

| Tecnologia | Versão | Uso |
|-----------|--------|-----|
| Python | 3.11+ | Linguagem principal |
| FastAPI | 0.115+ | Framework de API |
| SQLAlchemy | 2.0+ | ORM (mapeamento objeto-relacional) |
| Pydantic | 2.0+ | Validação de dados |
| SQLite | 3.x | Banco de dados (arquivo local) |
| Uvicorn | 0.34+ | Servidor ASGI |

## Licença

MIT — veja [LICENSE](LICENSE).

## Autor

**Bruno Gabriel Schuster Zarth** — [@zarth12](https://github.com/zarth12)
