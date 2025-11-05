# app/services/usuario_service.py
from sqlalchemy.orm import Session
from app.repositories.usuario_repo import UsuarioRepository
from app.models.usuario import Usuario


class UsuarioService:
    def __init__(self, db: Session):
        self.repo = UsuarioRepository(db)

    def criar(self, dados: dict):
        if "senha" not in dados or not dados["senha"]:
            raise ValueError("Senha é obrigatória")
        usuario = Usuario(**dados)
        return self.repo.create(usuario)

    def listar(self):
        return self.repo.get_all()

    def buscar(self, usuario_id: int):
        usuario = self.repo.get_by_id(usuario_id)
        if not usuario:
            raise ValueError(f"Usuario {usuario_id} não encontrado")
        return usuario

    def deletar(self, usuario_id: int):
        return self.repo.delete(usuario_id)
