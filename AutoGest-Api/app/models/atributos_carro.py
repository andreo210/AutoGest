# Importa os tipos de coluna e chave estrangeira usados na definição da tabela
from sqlalchemy import Column, Integer, String, ForeignKey

# Importa a função de relacionamento entre tabelas
from sqlalchemy.orm import relationship

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe AtributosCarro como um modelo ORM que representa a tabela "atributos_carro" no banco de dados
class AtributosCarro(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "atributos_carro"

    # Coluna 'id' como chave primária, com incremento automático
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Chave estrangeira que referencia o ID de um carro na tabela "carro"
    carro_id = Column(Integer, ForeignKey("carro.id"), nullable=False)

    # Título do atributo (ex: "Motor", "Combustível", "Cor")
    titulo = Column(String(255))

    # Especificação do atributo (ex: "1.6 Flex", "Gasolina", "Preto")
    especificacao = Column(String(255))

    # Ícone representando visualmente o atributo (ex: nome do arquivo ou URL da imagem)
    icone = Column(String(255))

    # Relacionamento com a tabela Carro
    # Permite acessar o objeto 'Carro' associado a este atributo
    # back_populates="atributos" indica que o outro lado da relação está definido na classe Carro
    carro = relationship("Carro", back_populates="atributos")
