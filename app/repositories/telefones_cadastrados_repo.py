# app/repositories/telefones_cadastrados_repo.py
from sqlalchemy.orm import Session
from app.models.telefone_cadastrado import TelefoneCadastrado


class TelefonesCadastradosRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, telefone: TelefoneCadastrado):
        self.db.add(telefone)
        self.db.commit()
        self.db.refresh(telefone)
        return telefone

    def get_all(self):
        return self.db.query(TelefoneCadastrado).all()

    def get_by_id(self, telefone_id: int):
        return self.db.query(TelefoneCadastrado).filter(TelefoneCadastrado.id == telefone_id).first()

    def update(self, telefone: TelefoneCadastrado):
        self.db.commit()
        self.db.refresh(telefone)
        return telefone

    def delete(self, telefone_id: int):
        obj = self.get_by_id(telefone_id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
        return obj
