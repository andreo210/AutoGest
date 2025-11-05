from pydantic import BaseModel


class RedeSocialBase(BaseModel):
    nome: str
    url: str
    icone: str


class RedeSocialCreate(RedeSocialBase):
    pass


class RedeSocialRead(RedeSocialBase):
    id: int

    class Config:
        from_attributes = True
