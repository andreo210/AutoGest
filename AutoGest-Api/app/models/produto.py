# Importa os tipos de coluna usados na definição da tabela
from sqlalchemy import Column, Integer, String, Text, Float, Boolean, ForeignKey

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe Produto como um modelo ORM que representa a tabela "produto" no banco de dados
class Produto(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "produto"

    # Coluna 'id' como chave primária, com incremento automático
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Nome do produto (obrigatório), até 255 caracteres
    nome = Column(String(255), nullable=False)

    # Descrição detalhada do produto (opcional)
    descricao = Column(Text)

    # Preço do produto como número decimal (opcional)
    preco = Column(Float)

    # Quantidade disponível em estoque (padrão: 0)
    quantidade_estoque = Column(Integer, default=0)

    # Marca do produto (opcional)
    marca = Column(String(100))

    # Indica se o produto está ativo para venda (padrão: True)
    ativo = Column(Boolean, default=True)

    # Chave estrangeira que referencia o ID de um carro na tabela "carro"
    # Representa o carro que o cliente tem interesse (opcional)
    categoria_id = Column(Integer, ForeignKey("categoria_produto.id"), nullable=True)
