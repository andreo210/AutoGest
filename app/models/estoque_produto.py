# Importa os tipos de coluna e chave estrangeira usados na definição da tabela
from sqlalchemy import Column, Integer, Float, ForeignKey, DateTime

# Importa a função 'func' para usar funções SQL como 'now()'
from sqlalchemy.sql import func

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe EstoqueProduto como um modelo ORM que representa a tabela "estoque_produto" no banco de dados
class EstoqueProduto(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "estoque_produto"

    # Coluna 'id' como chave primária, com incremento automático
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Chave estrangeira que referencia o produto ao qual este registro de estoque pertence
    produto_id = Column(Integer, ForeignKey("produto.id"), nullable=False)

    # Quantidade atual em estoque para o produto
    quantidade = Column(Integer, nullable=False)

    # Custo unitário de aquisição do produto
    custo_unitario = Column(Float, nullable=False)

    # Preço de venda unitário do produto
    preco_venda = Column(Float, nullable=False)

    # Data e hora da última atualização do estoque
    # Preenchida automaticamente com a data/hora atual no momento da criação do registro
    data_atualizacao = Column(DateTime(timezone=True), server_default=func.now())
