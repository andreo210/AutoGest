from sqlalchemy.orm import Session
from app.repositories.loja_usuario_repo import LojaUsuarioRepository
from app.models.loja_usuario import LojaUsuario


class LojaUsuarioService:
    def __init__(self, db: Session):
        self.repo = LojaUsuarioRepository(db)

    def associar(self, loja_id: int, usuario_id: int):
        obj = LojaUsuario(loja_id=loja_id, usuario_id=usuario_id)
        return self.repo.create(obj)

    def listar(self):
        return self.repo.get_all()

    def remover(self, loja_id: int, usuario_id: int):
        return self.repo.delete(loja_id, usuario_id)
