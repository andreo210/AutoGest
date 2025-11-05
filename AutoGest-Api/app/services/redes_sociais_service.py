# app/services/redes_sociais_service.py
from sqlalchemy.orm import Session
from app.repositories.redes_sociais_repo import RedesSociaisRepository
from app.models.rede_social import RedeSocial


class RedesSociaisService:
    def __init__(self, db: Session):
        self.repo = RedesSociaisRepository(db)

    def criar(self, dados: dict):
        rede = RedeSocial(**dados)
        return self.repo.create(rede)

    def listar(self):
        return self.repo.get_all()

    def buscar(self, rede_id: int):
        rede = self.repo.get_by_id(rede_id)
        if not rede:
            raise ValueError(f"RedeSocial {rede_id} não encontrada")
        return rede

    def deletar(self, rede_id: int):
        return self.repo.delete(rede_id)
