# app/repositories/carro_repo.py
from sqlalchemy.orm import Session
from app.models.carro import Carro
from app.models.atributos_carro import AtributosCarro
from sqlalchemy.orm import joinedload


class CarroRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, carro: Carro):
        self.db.add(carro)
        self.db.commit()
        self.db.refresh(carro)
        return carro

    def get_all(self):
        return (
            self.db.query(Carro)
            .options(joinedload(Carro.galeria))
            .options(joinedload(Carro.galeria))
            .all()
        )

    def get_by_id(self, carro_id: int):
        return (
               self.db.query(Carro)
                    .options(joinedload(Carro.galeria))
                    .options(joinedload(Carro.galeria))
                    .filter(Carro.id == carro_id)
                    .first()
        )

    def update(self, carro: Carro):
        self.db.commit()
        self.db.refresh(carro)
        return carro

    def delete(self, carro_id: int):
        carro = self.get_by_id(carro_id)
        if carro:
            self.db.delete(carro)
            self.db.commit()
        return carro
