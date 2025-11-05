# app/models/venda.py
from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base
from app.models.tipo_venda import TipoVenda  # garante que TipoVenda esteja carregado
from app.models.cliente import Cliente
from app.models.usuario import Usuario


class Venda(Base):
    __tablename__ = "venda"

    id = Column(Integer, primary_key=True, autoincrement=True)
    cliente_id = Column(Integer, ForeignKey("cliente.id"), nullable=False)
    usuario_id = Column(Integer, ForeignKey("usuario.id"), nullable=False)
    tipo_venda_id = Column(Integer, ForeignKey("tipo_venda.id"), nullable=False)
    valor_total = Column(Float)
    data_venda = Column(DateTime(timezone=True), server_default=func.now())
    observacao = Column(Text)

    # Relacionamentos
    cliente = relationship("Cliente")
    usuario = relationship("Usuario")
    tipo_venda = relationship("TipoVenda", back_populates="vendas")

    produtos = relationship("VendaProduto", back_populates="venda", cascade="all, delete-orphan")
    carros = relationship("VendaCarro", back_populates="venda", cascade="all, delete-orphan")
