# Exemplo: app/repositories/loja_usuario_repo.py
from sqlalchemy.orm import Session
from app.models.loja_usuario import LojaUsuario


class LojaUsuarioRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, loja_usuario: LojaUsuario):
        self.db.add(loja_usuario)
        self.db.commit()
        self.db.refresh(loja_usuario)
        return loja_usuario

    def get_all(self):
        return self.db.query(LojaUsuario).all()

    def delete(self, loja_id: int, usuario_id: int):
        obj = self.db.query(LojaUsuario).filter_by(loja_id=loja_id, usuario_id=usuario_id).first()
        if obj:
            self.db.delete(obj)
            self.db.commit()
        return obj
