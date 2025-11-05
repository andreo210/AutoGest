# app/repositories/cliente_repo.py
from sqlalchemy.orm import Session
from app.models.cliente import Cliente


class ClienteRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, cliente: Cliente):
        self.db.add(cliente)
        self.db.commit()
        self.db.refresh(cliente)
        return cliente

    def get_all(self):
        return self.db.query(Cliente).all()

    def get_by_id(self, cliente_id: int):
        return self.db.query(Cliente).filter(Cliente.id == cliente_id).first()

    def update(self, cliente: Cliente):
        self.db.commit()
        self.db.refresh(cliente)
        return cliente

    def delete(self, cliente_id: int):
        cliente = self.get_by_id(cliente_id)
        if cliente:
            self.db.delete(cliente)
            self.db.commit()
        return cliente
