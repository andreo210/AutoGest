from pydantic import BaseModel
from typing import Optional


class LojaBase(BaseModel):
    nome: str
    endereco: str
    telefone: Optional[str] = None
    email: Optional[str] = None
    fundacao: Optional[int] = None
    cnpj: Optional[str] = None
    descricao: Optional[str] = None
    banner: Optional[str] = None
    img_fachada: Optional[str] = None
    logo: Optional[str] = None


class LojaCreate(LojaBase):
    pass


class LojaRead(LojaBase):
    id: int

    class Config:
        from_attributes = True
