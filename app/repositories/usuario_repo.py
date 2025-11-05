# app/repositories/usuario_repo.py
from sqlalchemy.orm import Session
from app.models.usuario import Usuario


class UsuarioRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, usuario: Usuario):
        self.db.add(usuario)
        self.db.commit()
        self.db.refresh(usuario)
        return usuario

    def get_all(self):
        return self.db.query(Usuario).all()

    def get_by_id(self, usuario_id: int):
        return self.db.query(Usuario).filter(Usuario.id == usuario_id).first()

    def update(self, usuario: Usuario):
        self.db.commit()
        self.db.refresh(usuario)
        return usuario

    def delete(self, usuario_id: int):
        obj = self.get_by_id(usuario_id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
        return obj
