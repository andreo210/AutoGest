from pydantic import BaseModel


class VendaCarroBase(BaseModel):
    venda_id: int
    carro_id: int


class VendaCarroCreate(VendaCarroBase):
    pass


class VendaCarroRead(VendaCarroBase):
    class Config:
        from_attributes = True
