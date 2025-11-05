from pydantic import BaseModel


class CategoriaProdutoBase(BaseModel):
    nome: str
    descricao: str


class CategoriaProdutoCreate(CategoriaProdutoBase):
    pass


class CategoriaProdutoRead(CategoriaProdutoBase):
    id: int

    class Config:
        from_attributes = True
