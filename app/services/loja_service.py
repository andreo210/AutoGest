# app/services/loja_service.py
from sqlalchemy.orm import Session
from app.repositories.loja_repo import LojaRepository
from app.models.loja import Loja


class LojaService:
    def __init__(self, db: Session):
        self.repo = LojaRepository(db)

    def criar_loja(self, dados: dict) -> Loja:
        if "nome" not in dados or not dados["nome"]:
            raise ValueError("Nome da loja é obrigatório")
        loja = Loja(**dados)
        return self.repo.create(loja)

    def listar_lojas(self):
        return self.repo.get_all()

    def buscar_loja(self, loja_id: int):
        loja = self.repo.get_by_id(loja_id)
        if not loja:
            raise ValueError(f"Loja {loja_id} não encontrada")
        return loja

    def deletar_loja(self, loja_id: int):
        return self.repo.delete(loja_id)
