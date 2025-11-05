# app/models/tipo_venda.py
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.core.database import Base


class TipoVenda(Base):
    __tablename__ = "tipo_venda"

    id = Column(Integer, primary_key=True, autoincrement=True)
    descricao_tipo = Column(String(100), nullable=False)

    # Relacionamento com Venda
    vendas = relationship("Venda", back_populates="tipo_venda", cascade="all, delete-orphan")
