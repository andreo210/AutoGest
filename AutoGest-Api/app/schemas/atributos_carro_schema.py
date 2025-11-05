from pydantic import BaseModel
from typing import Optional


class AtributosCarroBase(BaseModel):
    titulo: str
    especificacao: Optional[str] = None
    icone: Optional[str] = None


class AtributosCarroCreate(AtributosCarroBase):
    carro_id: int


class AtributosCarroRead(AtributosCarroBase):
    id: int
    carro_id: int

    class Config:
        from_attributes = True
