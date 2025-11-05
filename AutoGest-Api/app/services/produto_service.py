# app/services/produto_service.py
from sqlalchemy.orm import Session
from app.repositories.produto_repo import ProdutoRepository
from app.models.produto import Produto


class ProdutoService:
    def __init__(self, db: Session):
        self.repo = ProdutoRepository(db)

    def criar_produto(self, dados: dict) -> Produto:
        if "preco" in dados and dados["preco"] is not None and dados["preco"] < 0:
            raise ValueError("Preço não pode ser negativo")
        produto = Produto(**dados)
        return self.repo.create(produto)

    def listar_produtos(self):
        return self.repo.get_all()

    def buscar_produto(self, produto_id: int):
        produto = self.repo.get_by_id(produto_id)
        if not produto:
            raise ValueError(f"Produto {produto_id} não encontrado")
        return produto

    def deletar_produto(self, produto_id: int):
        return self.repo.delete(produto_id)
