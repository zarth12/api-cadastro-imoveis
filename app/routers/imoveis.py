# app/routers/imoveis.py
# Endpoints da API para CRUD de imoveis.
#
# Cada funcao corresponde a uma rota HTTP:
#   POST   /imoveis        → cria um imovel
#   GET    /imoveis        → lista todos (com filtros)
#   GET    /imoveis/{id}   → busca por id
#   PUT    /imoveis/{id}   → atualiza um imovel
#   DELETE /imoveis/{id}   → remove um imovel

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.database import get_db
from app.models import Imovel
from app.schemas import ImovelCreate, ImovelUpdate, ImovelResponse, ImovelList

router = APIRouter(prefix="/imoveis", tags=["Imoveis"])


# ── POST /imoveis ──────────────────────────────────────────────────────
@router.post("/", response_model=ImovelResponse, status_code=201)
def criar_imovel(imovel: ImovelCreate, db: Session = Depends(get_db)):
    """
    Cria um novo imovel.

    Recebe os campos: endereco, tipo, preco, quartos, metragem.
    Retorna o imovel criado com o id gerado automaticamente.
    """
    # Validar tipo manualmente (o Pydantic so valida tipo do dado, nao o valor)
    tipos_validos = {"casa", "apartamento", "terreno", "comercial"}
    if imovel.tipo.lower() not in tipos_validos:
        raise HTTPException(
            status_code=422,
            detail=f"Tipo invalido. Use: {', '.join(tipos_validos)}",
        )

    db_imovel = Imovel(
        endereco=imovel.endereco,
        tipo=imovel.tipo.lower(),
        preco=imovel.preco,
        quartos=imovel.quartos,
        metragem=imovel.metragem,
    )
    db.add(db_imovel)
    db.commit()
    db.refresh(db_imovel)
    return db_imovel


# ── GET /imoveis ───────────────────────────────────────────────────────
@router.get("/", response_model=ImovelList)
def listar_imoveis(
    tipo: Optional[str] = Query(None, description="Filtrar por tipo"),
    preco_min: Optional[float] = Query(None, ge=0, description="Preco minimo"),
    preco_max: Optional[float] = Query(None, ge=0, description="Preco maximo"),
    page: int = Query(1, ge=1, description="Pagina atual"),
    page_size: int = Query(10, ge=1, le=100, description="Itens por pagina"),
    db: Session = Depends(get_db),
):
    """
    Lista imoveis com filtros opcionais e paginacao.

    Filtros: tipo, preco_min, preco_max.
    Paginacao: page e page_size (max 100 por pagina).
    """
    query = db.query(Imovel)

    # Aplicar filtros se fornecidos
    if tipo:
        query = query.filter(Imovel.tipo == tipo.lower())
    if preco_min is not None:
        query = query.filter(Imovel.preco >= preco_min)
    if preco_max is not None:
        query = query.filter(Imovel.preco <= preco_max)

    # Contar total antes da paginacao
    total = query.count()

    # Aplicar paginacao
    offset = (page - 1) * page_size
    imoveis = query.offset(offset).limit(page_size).all()

    return ImovelList(
        total=total,
        page=page,
        page_size=page_size,
        items=imoveis,
    )


# ── GET /imoveis/{id} ──────────────────────────────────────────────────
@router.get("/{imovel_id}", response_model=ImovelResponse)
def buscar_imovel(imovel_id: int, db: Session = Depends(get_db)):
    """
    Busca um imovel pelo id.

    Retorna 404 se nao existir.
    """
    imovel = db.query(Imovel).filter(Imovel.id == imovel_id).first()
    if not imovel:
        raise HTTPException(
            status_code=404,
            detail=f"Imovel com id {imovel_id} nao encontrado",
        )
    return imovel


# ── PUT /imoveis/{id} ──────────────────────────────────────────────────
@router.put("/{imovel_id}", response_model=ImovelResponse)
def atualizar_imovel(
    imovel_id: int,
    imovel_update: ImovelUpdate,
    db: Session = Depends(get_db),
):
    """
    Atualiza todos os campos de um imovel existente.

    Retorna 404 se nao existir.
    """
    imovel = db.query(Imovel).filter(Imovel.id == imovel_id).first()
    if not imovel:
        raise HTTPException(
            status_code=404,
            detail=f"Imovel com id {imovel_id} nao encontrado",
        )

    # Validar tipo
    tipos_validos = {"casa", "apartamento", "terreno", "comercial"}
    if imovel_update.tipo.lower() not in tipos_validos:
        raise HTTPException(
            status_code=422,
            detail=f"Tipo invalido. Use: {', '.join(tipos_validos)}",
        )

    # Atualizar campos
    imovel.endereco = imovel_update.endereco
    imovel.tipo = imovel_update.tipo.lower()
    imovel.preco = imovel_update.preco
    imovel.quartos = imovel_update.quartos
    imovel.metragem = imovel_update.metragem

    db.commit()
    db.refresh(imovel)
    return imovel


# ── DELETE /imoveis/{id} ───────────────────────────────────────────────
@router.delete("/{imovel_id}", status_code=204)
def remover_imovel(imovel_id: int, db: Session = Depends(get_db)):
    """
    Remove um imovel pelo id.

    Retorna 204 (sem conteudo) em sucesso.
    Retorna 404 se nao existir.
    """
    imovel = db.query(Imovel).filter(Imovel.id == imovel_id).first()
    if not imovel:
        raise HTTPException(
            status_code=404,
            detail=f"Imovel com id {imovel_id} nao encontrado",
        )

    db.delete(imovel)
    db.commit()
    # 204 = No Content (sucesso sem corpo de resposta)
