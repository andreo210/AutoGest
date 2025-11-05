from pydantic import BaseModel
from typing import Optional


class ProdutoBase(BaseModel):
    nome: str
    descricao: Optional[str] = None
    preco: Optional[float] = None
    quantidade_estoque: Optional[int] = 0
    #categoria: Optional[int] = None
    marca: Optional[str] = None


class ProdutoCreate(ProdutoBase):
    categoria_id: Optional[int] = None  # FK para Carro


class ProdutoRead(ProdutoBase):
    id: int

    class Config:
        from_attributes = True
