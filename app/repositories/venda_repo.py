# app/repositories/venda_repo.py
from sqlalchemy.orm import Session
from app.models.venda import Venda


class VendaRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, venda: Venda):
        self.db.add(venda)
        self.db.commit()
        self.db.refresh(venda)
        return venda

    def get_all(self):
        return self.db.query(Venda).all()

    def get_by_id(self, venda_id: int):
        return self.db.query(Venda).filter(Venda.id == venda_id).first()

    def update(self, venda: Venda):
        self.db.commit()
        self.db.refresh(venda)
        return venda

    def delete(self, venda_id: int):
        venda = self.get_by_id(venda_id)
        if venda:
            self.db.delete(venda)
            self.db.commit()
        return venda
