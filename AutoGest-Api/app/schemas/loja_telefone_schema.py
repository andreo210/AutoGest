from pydantic import BaseModel


class LojaTelefoneBase(BaseModel):
    loja_id: int
    telefone_id: int


class LojaTelefoneCreate(LojaTelefoneBase):
    pass


class LojaTelefoneRead(LojaTelefoneBase):
    class Config:
        from_attributes = True
