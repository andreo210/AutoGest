# app/repositories/loja_rede_social_repo.py
from sqlalchemy.orm import Session
from app.models.loja_rede_social import LojaRedeSocial


class LojaRedeSocialRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, loja_rede: LojaRedeSocial):
        self.db.add(loja_rede)
        self.db.commit()
        self.db.refresh(loja_rede)
        return loja_rede

    def get_all(self):
        return self.db.query(LojaRedeSocial).all()

    def delete(self, loja_id: int, rede_social_id: int):
        obj = self.db.query(LojaRedeSocial).filter_by(loja_id=loja_id, rede_social_id=rede_social_id).first()
        if obj:
            self.db.delete(obj)
            self.db.commit()
        return obj
