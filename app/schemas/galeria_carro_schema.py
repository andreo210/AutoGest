from pydantic import BaseModel


class GaleriaCarroBase(BaseModel):
    imagem: str


class GaleriaCarroCreate(GaleriaCarroBase):
    carro_id: int


class GaleriaCarroRead(GaleriaCarroBase):
    id: int
    carro_id: int

    class Config:
        from_attributes = True
