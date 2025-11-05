# app/services/estoque_produto_service.py
from sqlalchemy.orm import Session
from app.repositories.estoque_produto_repo import EstoqueProdutoRepository
from app.models.estoque_produto import EstoqueProduto


class EstoqueProdutoService:
    def __init__(self, db: Session):
        self.repo = EstoqueProdutoRepository(db)

    def adicionar(self, dados: dict):
        estoque = EstoqueProduto(**dados)
        return self.repo.create(estoque)

    def listar(self):
        return self.repo.get_all()

    def buscar(self, estoque_id: int):
        estoque = self.repo.get_by_id(estoque_id)
        if not estoque:
            raise ValueError(f"Estoque {estoque_id} não encontrado")
        return estoque

    def deletar(self, estoque_id: int):
        return self.repo.delete(estoque_id)
