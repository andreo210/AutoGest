# app/services/cliente_service.py
from sqlalchemy.orm import Session
from app.repositories.cliente_repo import ClienteRepository
from app.models.cliente import Cliente


class ClienteService:
    def __init__(self, db: Session):
        self.repo = ClienteRepository(db)

    def criar_cliente(self, dados: dict) -> Cliente:
        if "email" not in dados or not dados["email"]:
            raise ValueError("Email é obrigatório")
        cliente = Cliente(**dados)
        return self.repo.create(cliente)

    def listar_clientes(self):
        return self.repo.get_all()

    def buscar_cliente(self, cliente_id: int):
        cliente = self.repo.get_by_id(cliente_id)
        if not cliente:
            raise ValueError(f"Cliente {cliente_id} não encontrado")
        return cliente

    def deletar_cliente(self, cliente_id: int):
        return self.repo.delete(cliente_id)
