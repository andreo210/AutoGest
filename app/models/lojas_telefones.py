# Importa os tipos de coluna, chave estrangeira e restrição de chave primária composta
from sqlalchemy import Column, Integer, ForeignKey, PrimaryKeyConstraint

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe LojaTelefone como um modelo ORM que representa a tabela "loja_telefones"
# Essa tabela é usada para criar uma relação muitos-para-muitos entre lojas e telefones cadastrados
class LojaTelefone(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "loja_telefones"

    # Chave estrangeira que referencia o ID da loja na tabela "loja"
    # ondelete="CASCADE" garante que, se a loja for excluída, os registros relacionados também serão apagados
    loja_id = Column(Integer, ForeignKey("loja.id", ondelete="CASCADE"), nullable=False)

    # Chave estrangeira que referencia o ID do telefone na tabela "telefones_cadastrados"
    # Também com exclusão em cascata
    telefone_id = Column(Integer, ForeignKey("telefones_cadastrados.id", ondelete="CASCADE"), nullable=False)

    # Define uma chave primária composta por loja_id e telefone_id
    # Isso garante que não haja duplicidade de associação entre uma loja e um telefone
    __table_args__ = (
        PrimaryKeyConstraint("loja_id", "telefone_id"),
    )
