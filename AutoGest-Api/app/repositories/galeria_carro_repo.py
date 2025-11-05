# app/repositories/galeria_carro_repo.py
from sqlalchemy.orm import Session
from app.models.galeria_carro import GaleriaCarro


class GaleriaCarroRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, galeria: GaleriaCarro):
        self.db.add(galeria)
        self.db.commit()
        self.db.refresh(galeria)
        return galeria

    def get_all(self):
        return self.db.query(GaleriaCarro).all()

    def get_by_carro(self, carro_id: int):
        return self.db.query(GaleriaCarro).filter_by(carro_id=carro_id).all()

    def delete(self, galeria_id: int):
        obj = self.db.query(GaleriaCarro).filter_by(id=galeria_id).first()
        if obj:
            self.db.delete(obj)
            self.db.commit()
        return obj
