# Importa os tipos de coluna e chave estrangeira usados na definição da tabela
from sqlalchemy import Column, Integer, Text, ForeignKey, LargeBinary

# Importa a função de relacionamento entre tabelas
from sqlalchemy.orm import relationship

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe GaleriaCarro como um modelo ORM que representa a tabela "galeria_carro" no banco de dados
class GaleriaCarro(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "galeria_carro"

    # Coluna 'id' como chave primária, com incremento automático
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Chave estrangeira que referencia o ID de um carro na tabela "carro"
    carro_id = Column(Integer, ForeignKey("carro.id"), nullable=False)

    # Caminho ou URL da imagem relacionada ao carro
    imagem = Column(LargeBinary)

    # Relacionamento com a tabela Carro
    # Permite acessar o objeto 'Carro' associado a esta imagem
    # back_populates="galeria" indica que o outro lado da relação está definido na classe Carro
    carro = relationship("Carro", back_populates="galeria")
