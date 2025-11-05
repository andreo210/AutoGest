# app/services/telefones_cadastrados_service.py
from sqlalchemy.orm import Session
from app.repositories.telefones_cadastrados_repo import TelefonesCadastradosRepository
from app.models.telefone_cadastrado import TelefoneCadastrado


class TelefonesCadastradosService:
    def __init__(self, db: Session):
        self.repo = TelefonesCadastradosRepository(db)

    def criar(self, dados: dict):
        telefone = TelefoneCadastrado(**dados)
        return self.repo.create(telefone)

    def listar(self):
        return self.repo.get_all()

    def buscar(self, telefone_id: int):
        telefone = self.repo.get_by_id(telefone_id)
        if not telefone:
            raise ValueError(f"Telefone {telefone_id} não encontrado")
        return telefone

    def deletar(self, telefone_id: int):
        return self.repo.delete(telefone_id)
