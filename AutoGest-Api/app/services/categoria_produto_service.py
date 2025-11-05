# app/services/produto_service.py
from sqlalchemy.orm import Session
from app.repositories.categoria_produto_repo import CategoriaProdutoRepository
from app.models.categoria_produto import CategoriaProduto


class CategoriaProdutoService:
    def __init__(self, db: Session):
        self.repo = CategoriaProdutoRepository(db)

    def criar_produto(self, dados: dict) -> CategoriaProduto:
        produto = CategoriaProduto(**dados)
        return self.repo.create(produto)

    def listar_produtos(self):
        return self.repo.get_all()

    def buscar_produto(self, produto_id: int):
        produto = self.repo.get_by_id(produto_id)
        if not produto:
            raise ValueError(f"Categoria produto {produto_id} não encontrado")
        return produto

    def deletar_produto(self, produto_id: int):
        return self.repo.delete(produto_id)
