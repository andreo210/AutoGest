# app/repositories/produto_repo.py
from sqlalchemy.orm import Session
from app.models.categoria_produto import CategoriaProduto


class CategoriaProdutoRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, produto: CategoriaProduto):
        self.db.add(produto)
        self.db.commit()
        self.db.refresh(produto)
        return produto

    def get_all(self):
        return self.db.query(CategoriaProduto).all()

    def get_by_id(self, produto_id: int):
        return self.db.query(CategoriaProduto).filter(CategoriaProduto.id == produto_id).first()

    def update(self, produto: CategoriaProduto):
        self.db.commit()
        self.db.refresh(produto)
        return produto

    def delete(self, produto_id: int):
        produto = self.get_by_id(produto_id)
        if produto:
            self.db.delete(produto)
            self.db.commit()
        return produto
