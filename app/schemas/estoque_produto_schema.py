# app/schemas/estoque_produto_schema.py
from pydantic import BaseModel
from typing import Optional


# Schema base para criação
class EstoqueProdutoBase(BaseModel):
    produto_id: int
    quantidade: int
    custo_unitario: Optional[float] = None
    preco_venda: Optional[float] = None


# Schema para criação
class EstoqueProdutoCreate(EstoqueProdutoBase):
    produto_id: Optional[int] = None  # FK para Carro


# Schema de leitura
class EstoqueProdutoRead(EstoqueProdutoBase):
    id: int

    model_config = {
        "from_attributes": True  # Pydantic v2 substitui orm_mode
    }
