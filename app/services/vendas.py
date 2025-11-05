# app/services/venda_service.py
from sqlalchemy.orm import Session
from app.repositories.venda_repo import VendaRepository
from app.repositories.venda_produto_repo import VendaProdutoRepository
from app.repositories.venda_carro_repo import VendaCarroRepository
from app.models.venda import Venda
from app.models.venda_produto import VendaProduto
from app.models.venda_carro import VendaCarro


class VendaService:
    def __init__(self, db: Session):
        self.venda_repo = VendaRepository(db)
        self.venda_produto_repo = VendaProdutoRepository(db)
        self.venda_carro_repo = VendaCarroRepository(db)

    def criar_venda(self, cliente_id: int, produtos_ids: list[int], carros_ids: list[int]):
        venda = Venda(cliente_id=cliente_id)
        venda = self.venda_repo.create(venda)

        for produto_id in produtos_ids:
            vp = VendaProduto(venda_id=venda.id, produto_id=produto_id)
            self.venda_produto_repo.create(vp)

        for carro_id in carros_ids:
            vc = VendaCarro(venda_id=venda.id, carro_id=carro_id)
            self.venda_carro_repo.create(vc)

        return venda

    def listar_vendas(self):
        return self.venda_repo.get_all()

    def buscar_venda(self, venda_id: int):
        venda = self.venda_repo.get_by_id(venda_id)
        if not venda:
            raise ValueError(f"Venda {venda_id} não encontrada")
        return venda

    def deletar_venda(self, venda_id: int):
        return self.venda_repo.delete(venda_id)
