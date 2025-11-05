from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey, String
from sqlalchemy.sql import func
from app.core.database import Base

class Venda(Base):
    __tablename__ = "venda"

    id = Column(Integer, primary_key=True, autoincrement=True)
    cliente_id = Column(Integer, ForeignKey("cliente.id"))
    tipo = Column(String(20))  # "carro" ou "produto"
    item_id = Column(Integer)  # ID do carro ou produto
    valor = Column(Float)
    data_venda = Column(DateTime(timezone=True), server_default=func.now())
