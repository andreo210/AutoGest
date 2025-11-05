# Importa os tipos de coluna, chave estrangeira e restrição de chave primária composta
from sqlalchemy import Column, Integer, ForeignKey, PrimaryKeyConstraint
from sqlalchemy.orm import relationship
# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe VendaProduto como um modelo ORM que representa a tabela "venda_produto"
# Essa tabela é usada para mapear a relação entre vendas e produtos (muitos-para-muitos)
class VendaProduto(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "venda_produto"

    # Chave estrangeira que referencia o ID da venda na tabela "venda"
    # ondelete="CASCADE" garante que, se a venda for excluída, os registros relacionados também serão
    venda_id = Column(Integer, ForeignKey("venda.id", ondelete="CASCADE"), nullable=False)

    # Chave estrangeira que referencia o ID do produto na tabela "produto"
    # Também com exclusão em cascata
    produto_id = Column(Integer, ForeignKey("produto.id", ondelete="CASCADE"), nullable=False)

    # Quantidade do produto incluída na venda (padrão: 1)
    quantidade = Column(Integer, default=1)

    venda = relationship("Venda", back_populates="produtos")

    # Define uma chave primária composta por venda_id e produto_id
    # Isso garante que não haja duplicidade de produtos dentro da mesma venda
    __table_args__ = (
        PrimaryKeyConstraint("venda_id", "produto_id"),
    )
