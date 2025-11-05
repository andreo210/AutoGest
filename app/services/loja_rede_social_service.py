# app/services/loja_rede_social_service.py
from sqlalchemy.orm import Session
from app.repositories.loja_rede_social_repo import LojaRedeSocialRepository
from app.models.loja_rede_social import LojaRedeSocial


class LojaRedeSocialService:
    def __init__(self, db: Session):
        self.repo = LojaRedeSocialRepository(db)

    def associar(self, loja_id: int, rede_social_id: int):
        obj = LojaRedeSocial(loja_id=loja_id, rede_social_id=rede_social_id)
        return self.repo.create(obj)

    def listar(self):
        return self.repo.get_all()

    def remover(self, loja_id: int, rede_social_id: int):
        return self.repo.delete(loja_id, rede_social_id)
