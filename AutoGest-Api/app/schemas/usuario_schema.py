from pydantic import BaseModel
from typing import Optional


class UsuarioBase(BaseModel):
    nome: str
    tipo_usuario: str


class UsuarioCreate(UsuarioBase):
    senha: str  # senha é enviada apenas na criação


class UsuarioRead(UsuarioBase):
    id: int

    class Config:
        from_attributes = True
