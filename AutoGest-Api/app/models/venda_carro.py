# Importa os tipos de coluna, chave estrangeira e restrição de chave primária composta
from sqlalchemy import Column, Integer, ForeignKey, PrimaryKeyConstraint
from sqlalchemy.orm import relationship
# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe VendaCarro como um modelo ORM que representa a tabela "venda_carro"
# Essa tabela é usada para mapear a relação entre vendas e carros (muitos-para-muitos)
class VendaCarro(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "venda_carro"

    # Chave estrangeira que referencia o ID da venda na tabela "venda"
    # ondelete="CASCADE" garante que, se a venda for excluída, os registros relacionados também serão
    venda_id = Column(Integer, ForeignKey("venda.id", ondelete="CASCADE"), nullable=False)

    # Chave estrangeira que referencia o ID do carro na tabela "carro"
    # Também com exclusão em cascata
    carro_id = Column(Integer, ForeignKey("carro.id", ondelete="CASCADE"), nullable=False)

    venda = relationship("Venda", back_populates="carros")

    # Define uma chave primária composta por venda_id e carro_id
    # Isso garante que não haja duplicidade de carros dentro da mesma venda
    __table_args__ = (
        PrimaryKeyConstraint("venda_id", "carro_id"),
    )
