from pydantic import BaseModel
from typing import Optional, List
from decimal import Decimal  # Importe Decimal para valores monetários
from app.schemas.galeria_carro_schema import GaleriaCarroRead
from app.schemas.atributos_carro_schema import AtributosCarroRead


class CarroBase(BaseModel):
    nome: str
    descricao: Optional[str] = None    
    preco: Optional[Decimal] = None
    preco_novo: Optional[Decimal] = None    
    ano: Optional[int] = None
    km: Optional[int] = None     
    usado: Optional[bool] = False
    automatico: Optional[bool] = False
    vendido: Optional[bool] = False
    valor_venda: Optional[Decimal] = None
    valor_compra: Optional[Decimal] = None    
    ativo: Optional[bool] = True
    galeria: Optional[GaleriaCarroRead] = None
    atributos: Optional[AtributosCarroRead] = None


class CarroCreate(CarroBase):
    pass


class CarroRead(CarroBase):
    id: int

    class Config:
        from_attributes = True