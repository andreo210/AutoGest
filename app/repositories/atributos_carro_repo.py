# app/repositories/atributos_carro_repo.py
from sqlalchemy.orm import Session
from app.models.atributos_carro import AtributosCarro


class AtributosCarroRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, atributo: AtributosCarro):
        self.db.add(atributo)
        self.db.commit()
        self.db.refresh(atributo)
        return atributo

    def get_all(self):
        return self.db.query(AtributosCarro).all()

    def get_by_carro(self, carro_id: int):
        return self.db.query(AtributosCarro).filter_by(carro_id=carro_id).all()

    def delete(self, atributo_id: int):
        obj = self.db.query(AtributosCarro).filter_by(id=atributo_id).first()
        if obj:
            self.db.delete(obj)
            self.db.commit()
        return obj
