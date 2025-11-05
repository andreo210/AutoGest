# app/repositories/loja_telefone_repo.py
from sqlalchemy.orm import Session
from app.models.lojas_telefones import LojaTelefone


class LojaTelefoneRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, loja_telefone: LojaTelefone):
        self.db.add(loja_telefone)
        self.db.commit()
        self.db.refresh(loja_telefone)
        return loja_telefone

    def get_all(self):
        return self.db.query(LojaTelefone).all()

    def delete(self, loja_id: int, telefone_id: int):
        obj = self.db.query(LojaTelefone).filter_by(loja_id=loja_id, telefone_id=telefone_id).first()
        if obj:
            self.db.delete(obj)
            self.db.commit()
        return obj
