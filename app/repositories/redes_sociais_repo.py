# app/repositories/redes_sociais_repo.py
from sqlalchemy.orm import Session
from app.models.rede_social import RedeSocial


class RedesSociaisRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, rede: RedeSocial):
        self.db.add(rede)
        self.db.commit()
        self.db.refresh(rede)
        return rede

    def get_all(self):
        return self.db.query(RedeSocial).all()

    def get_by_id(self, rede_id: int):
        return self.db.query(RedeSocial).filter(RedeSocial.id == rede_id).first()

    def update(self, rede: RedeSocial):
        self.db.commit()
        self.db.refresh(rede)
        return rede

    def delete(self, rede_id: int):
        obj = self.get_by_id(rede_id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
        return obj
