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

    def criar_venda(
            self, 
            cliente_id: int,
            tipo_venda_id: int, 
            usuario_id: int, 
            produtos_ids: list[int], 
            carros_ids: list[int], 
            observacao: str = ""
  ):
        venda = Venda(
            cliente_id=cliente_id,
            tipo_venda_id=tipo_venda_id,
            usuario_id=usuario_id,
            observacao=observacao

        )
        # 2️⃣ Cria as listas de objetos relacionados (em memória)
        venda.produtos = [VendaProduto(produto_id=pid) for pid in produtos_ids]
        venda.carros = [VendaCarro(carro_id=cid) for cid in carros_ids]

        venda = self.venda_repo.create(venda)  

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
