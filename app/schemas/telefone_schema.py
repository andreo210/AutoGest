from pydantic import BaseModel


class TelefoneBase(BaseModel):
    telefone: str
    whatsapp: bool = False
    principal: bool = False


class TelefoneCreate(TelefoneBase):
    pass


class TelefoneRead(TelefoneBase):
    id: int

    class Config:
        from_attributes = True
