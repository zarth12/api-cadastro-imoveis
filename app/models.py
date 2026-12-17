# app/models.py
# Modelo do banco de dados — define a tabela "imoveis".
#
# Cada atributo da classe vira uma coluna na tabela.
# O SQLAlchemy cuida do SQL automaticamente (ORM).

from sqlalchemy import Column, Integer, String, Float
from app.database import Base


class Imovel(Base):
    """Tabela de imoveis no banco de dados."""

    __tablename__ = "imoveis"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    endereco = Column(String, nullable=False)          # Texto livre do endereco
    tipo = Column(String, nullable=False)               # casa, apartamento, terreno, comercial
    preco = Column(Float, nullable=False)               # Preco em reais
    quartos = Column(Integer, default=0)                # Numero de quartos (0 para terrenos)
    metragem = Column(Float, nullable=False)            # Area em metros quadrados

    def __repr__(self):
        """Representacao legivel do objeto (usada em print/debug)."""
        return f"<Imovel(id={self.id}, endereco='{self.endereco}', tipo='{self.tipo}')>"
