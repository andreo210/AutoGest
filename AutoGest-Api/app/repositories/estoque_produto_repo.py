# app/repositories/estoque_produto_repo.py
from sqlalchemy.orm import Session
from app.models.estoque_produto import EstoqueProduto


class EstoqueProdutoRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, estoque: EstoqueProduto):
        self.db.add(estoque)
        self.db.commit()
        self.db.refresh(estoque)
        return estoque

    def get_all(self):
        return self.db.query(EstoqueProduto).all()

    def get_by_id(self, estoque_id: int):
        return self.db.query(EstoqueProduto).filter(EstoqueProduto.id == estoque_id).first()

    def update(self, estoque: EstoqueProduto):
        self.db.commit()
        self.db.refresh(estoque)
        return estoque

    def delete(self, estoque_id: int):
        obj = self.get_by_id(estoque_id)
        if obj:
            self.db.delete(obj)
            self.db.commit()
        return obj
