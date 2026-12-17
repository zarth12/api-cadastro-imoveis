# app/schemas.py
# Validacao de dados de entrada e saida usando Pydantic.
#
# O Pydantic garante que os dados recebidos sao validos
# antes de chegarem ao banco. Se algo estiver errado,
# ele retorna automaticamente um erro 422 com detalhes.

from pydantic import BaseModel, Field
from typing import Optional


class ImovelBase(BaseModel):
    """Schema base — campos compartilhados entre entrada e saida."""

    endereco: str = Field(..., min_length=5, description="Endereco completo do imovel")
    tipo: str = Field(..., description="Tipo: casa, apartamento, terreno ou comercial")
    preco: float = Field(..., gt=0, description="Preco deve ser maior que zero")
    quartos: int = Field(default=0, ge=0, description="Numero de quartos (minimo 0)")
    metragem: float = Field(..., gt=0, description="Metragem deve ser maior que zero")


class ImovelCreate(ImovelBase):
    """Schema para criacao de um novo imovel (POST)."""
    pass


class ImovelUpdate(ImovelBase):
    """Schema para atualizacao de um imovel existente (PUT)."""
    pass


class ImovelResponse(ImovelBase):
    """Schema para resposta da API — inclui o id gerado."""

    id: int

    class Config:
        from_attributes = True  # Compativel com SQLAlchemy models


class ImovelList(BaseModel):
    """Schema para resposta de lista de imoveis com paginacao."""

    total: int
    page: int
    page_size: int
    items: list[ImovelResponse]
