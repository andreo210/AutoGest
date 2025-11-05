from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class VendaBase(BaseModel):
    cliente_id: int
    data_venda: Optional[datetime] = None


class VendaCreate(VendaBase):
    usuario_id: int
    tipo_venda_id: int
    cliente_id: int
    observacao: Optional[str] = ""
    produtos_ids: Optional[List[int]] = []
    carros_ids: Optional[List[int]] = []


class VendaRead(VendaBase):
    id: int
    produtos_ids: Optional[List[int]] = []
    carros_ids: Optional[List[int]] = []

    class Config:
        orm_mode = True
