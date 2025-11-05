from pydantic import BaseModel
from typing import  Optional


class LojaRedeSocialBase(BaseModel):
    loja_id: int
    rede_social_id: int


class LojaRedeSocialCreate(LojaRedeSocialBase):
    rede_social_id: Optional[int] = None  
    loja_id: Optional[int] = None


class LojaRedeSocialRead(LojaRedeSocialBase):
    class Config:
        from_attributes = True
