# app/services/carro_service.py
import base64
from sqlalchemy.orm import Session
from app.repositories.carro_repo import CarroRepository
from app.models.carro import Carro
from app.models.atributos_carro import AtributosCarro
from app.models.galeria_carro import GaleriaCarro


class CarroService:
    def __init__(self, db: Session):
        self.repo = CarroRepository(db)

    def criar_carro(self, dados: dict) -> Carro:
        # Validar preços
        if "preco" in dados and dados["preco"] is not None and float(dados["preco"]) < 0:
            raise ValueError("Preço não pode ser negativo")

        # Separar relacionamentos do carro
        galeria_data = dados.pop("galeria", None)
        atributos_data = dados.pop("atributos", None)

        # Criar carro principal
        carro = Carro(**dados)

        # Galeria (imagem em base64 → bytes)
        if galeria_data:
            imagem_base64 = galeria_data.get("imagem")
            if imagem_base64:
                try:
                    imagem_bytes = base64.b64decode(imagem_base64)
                except Exception:
                    raise ValueError("Imagem inválida: não está em formato Base64.")
                galeria = GaleriaCarro(imagem=imagem_bytes)
                carro.galeria = galeria  
                      

        # Criar instâncias ORM para relacionamentosm
        if atributos_data:
            carro.atributos = AtributosCarro(**atributos_data)  # um-para-um

        # Salvar tudo de uma vez
        carro = self.repo.create(carro)

        if carro.galeria and carro.galeria.imagem:
            carro.galeria.imagem = base64.b64encode(carro.galeria.imagem).decode('utf-8')
        return carro

    def listar_carros(self):
        carros = self.repo.get_all()
        # Converter bytes em base64 para cada carro/galeria
        for carro in carros:
            if carro.galeria and carro.galeria.imagem:
                carro.galeria.imagem = base64.b64encode(carro.galeria.imagem).decode('utf-8')
        return carros

    def buscar_carro(self, carro_id: int):
        carro = self.repo.get_by_id(carro_id)        
        if not carro:
            raise ValueError(f"Carro {carro_id} não encontrado")
        if carro.galeria and carro.galeria.imagem:
            carro.galeria.imagem = base64.b64encode(carro.galeria.imagem).decode('utf-8')
        return carro

    def deletar_carro(self, carro_id: int):
        return self.repo.delete(carro_id)
