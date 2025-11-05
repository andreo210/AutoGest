# app/repositories/venda_produto_repo.py
from sqlalchemy.orm import Session
from app.models.venda_produto import VendaProduto


class VendaProdutoRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, venda_produto: VendaProduto):
        self.db.add(venda_produto)
        self.db.commit()
        self.db.refresh(venda_produto)
        return venda_produto

    def get_all(self):
        return self.db.query(VendaProduto).all()

    def delete(self, venda_id: int, produto_id: int):
        obj = self.db.query(VendaProduto).filter_by(venda_id=venda_id, produto_id=produto_id).first()
        if obj:
            self.db.delete(obj)
            self.db.commit()
        return obj
