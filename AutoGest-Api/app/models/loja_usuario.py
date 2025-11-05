# Importa os tipos de coluna e chave estrangeira usados na definição da tabela
from sqlalchemy import Column, Integer, ForeignKey, PrimaryKeyConstraint

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe LojaUsuario como um modelo ORM que representa a tabela "loja_usuario"
# Essa tabela é usada para criar uma relação muitos-para-muitos entre lojas e usuários
class LojaUsuario(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "loja_usuario"

    # Chave estrangeira que referencia o ID da loja na tabela "loja"
    # ondelete="CASCADE" garante que, se a loja for excluída, os registros relacionados também serão
    loja_id = Column(Integer, ForeignKey("loja.id", ondelete="CASCADE"), nullable=False)

    # Chave estrangeira que referencia o ID do usuário na tabela "usuario"
    # Também com exclusão em cascata
    usuario_id = Column(Integer, ForeignKey("usuario.id", ondelete="CASCADE"), nullable=False)

    # Define uma chave primária composta pelos campos loja_id e usuario_id
    # Isso garante que não haja duplicidade de associação entre uma loja e um usuário
    __table_args__ = (
        PrimaryKeyConstraint("loja_id", "usuario_id"),
    )
