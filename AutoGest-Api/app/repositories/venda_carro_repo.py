# app/repositories/venda_carro_repo.py
from sqlalchemy.orm import Session
from app.models.venda_carro import VendaCarro


class VendaCarroRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, venda_carro: VendaCarro):
        self.db.add(venda_carro)
        self.db.commit()
        self.db.refresh(venda_carro)
        return venda_carro

    def get_all(self):
        return self.db.query(VendaCarro).all()

    def delete(self, venda_id: int, carro_id: int):
        obj = self.db.query(VendaCarro).filter_by(venda_id=venda_id, carro_id=carro_id).first()
        if obj:
            self.db.delete(obj)
            self.db.commit()
        return obj
