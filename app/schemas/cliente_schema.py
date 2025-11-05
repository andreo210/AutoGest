from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class ClienteBase(BaseModel):
    nome: str
    telefone: Optional[str] = None
    email: str
    observacao: Optional[str] = None


class ClienteCreate(ClienteBase):
    carro_interesse: Optional[int] = None  # FK para Carro


class ClienteRead(ClienteBase):
    id: int
    data_cadastro: datetime
    carro_interesse: Optional[int] = None

    class Config:
        from_attributes = True
