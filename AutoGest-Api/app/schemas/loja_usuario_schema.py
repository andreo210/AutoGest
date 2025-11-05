from pydantic import BaseModel


class LojaUsuarioBase(BaseModel):
    loja_id: int
    usuario_id: int


class LojaUsuarioCreate(LojaUsuarioBase):
    pass


class LojaUsuarioRead(LojaUsuarioBase):
    class Config:
        from_attributes = True
