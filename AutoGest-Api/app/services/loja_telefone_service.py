# app/services/loja_telefone_service.py
from sqlalchemy.orm import Session
from app.repositories.loja_telefone_repo import LojaTelefoneRepository
from app.models.lojas_telefones import LojaTelefone


class LojaTelefoneService:
    def __init__(self, db: Session):
        self.repo = LojaTelefoneRepository(db)

    def associar(self, loja_id: int, telefone_id: int):
        obj = LojaTelefone(loja_id=loja_id, telefone_id=telefone_id)
        return self.repo.create(obj)

    def listar(self):
        return self.repo.get_all()

    def remover(self, loja_id: int, telefone_id: int):
        return self.repo.delete(loja_id, telefone_id)
