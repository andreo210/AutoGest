# Importa os tipos de coluna e chave estrangeira usados na definição da tabela
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey

# Importa a função 'func' para usar funções SQL como 'now()'
from sqlalchemy.sql import func

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe Cliente como um modelo ORM que representa a tabela "cliente" no banco de dados
class CategoriaProduto(Base):
    __tablename__ = "categoria_produto"
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    descricao = Column(String(100), nullable=False)

