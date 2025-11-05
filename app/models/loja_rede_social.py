# Importa os tipos de coluna e chave estrangeira usados na definição da tabela
from sqlalchemy import Column, Integer, ForeignKey, PrimaryKeyConstraint

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe LojaRedeSocial como um modelo ORM que representa a tabela "loja_redes_sociais"
# Essa tabela é usada para criar uma relação muitos-para-muitos entre lojas e redes sociais
class LojaRedeSocial(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "loja_redes_sociais"

    # Chave estrangeira que referencia o ID da loja na tabela "loja"
    # ondelete="CASCADE" garante que, se a loja for excluída, os registros relacionados também serão
    loja_id = Column(Integer, ForeignKey("loja.id", ondelete="CASCADE"), nullable=False)

    # Chave estrangeira que referencia o ID da rede social na tabela "redes_sociais"
    # Também com exclusão em cascata
    rede_social_id = Column(Integer, ForeignKey("redes_sociais.id", ondelete="CASCADE"), nullable=False)

    # Define uma chave primária composta pelos campos loja_id e rede_social_id
    # Isso garante que não haja duplicidade de associação entre uma loja e uma rede social
    __table_args__ = (
        PrimaryKeyConstraint("loja_id", "rede_social_id"),
    )
