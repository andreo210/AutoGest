# app/services/venda_produto_service.py
from sqlalchemy.orm import Session
from app.repositories.venda_produto_repo import VendaProdutoRepository
from app.models.venda_produto import VendaProduto


class VendaProdutoService:
    def __init__(self, db: Session):
        self.repo = VendaProdutoRepository(db)

    def adicionar(self, venda_id: int, produto_id: int, quantidade: int = 1):
        obj = VendaProduto(venda_id=venda_id, produto_id=produto_id, quantidade=quantidade)
        return self.repo.create(obj)

    def listar(self):
        return self.repo.get_all()

    def remover(self, venda_id: int, produto_id: int):
        return self.repo.delete(venda_id, produto_id)
