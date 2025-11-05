# app/repositories/loja_repo.py
from sqlalchemy.orm import Session
from app.models.loja import Loja


class LojaRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, loja: Loja):
        self.db.add(loja)
        self.db.commit()
        self.db.refresh(loja)
        return loja

    def get_all(self):
        return self.db.query(Loja).all()

    def get_by_id(self, loja_id: int):
        return self.db.query(Loja).filter(Loja.id == loja_id).first()

    def update(self, loja: Loja):
        self.db.commit()
        self.db.refresh(loja)
        return loja

    def delete(self, loja_id: int):
        loja = self.get_by_id(loja_id)
        if loja:
            self.db.delete(loja)
            self.db.commit()
        return loja
