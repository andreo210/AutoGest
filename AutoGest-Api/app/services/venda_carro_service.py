# app/services/venda_carro_service.py
from sqlalchemy.orm import Session
from app.repositories.venda_carro_repo import VendaCarroRepository
from app.models.venda_carro import VendaCarro


class VendaCarroService:
    def __init__(self, db: Session):
        self.repo = VendaCarroRepository(db)

    def adicionar(self, venda_id: int, carro_id: int):
        obj = VendaCarro(venda_id=venda_id, carro_id=carro_id)
        return self.repo.create(obj)

    def listar(self):
        return self.repo.get_all()

    def remover(self, venda_id: int, carro_id: int):
        return self.repo.delete(venda_id, carro_id)
