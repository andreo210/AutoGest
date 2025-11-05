# Importa os tipos de coluna e chave estrangeira usados na definição da tabela
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey

# Importa a função 'func' para usar funções SQL como 'now()'
from sqlalchemy.sql import func

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe Cliente como um modelo ORM que representa a tabela "cliente" no banco de dados
class Cliente(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "cliente"

    # Coluna 'id' como chave primária, com incremento automático
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Nome do cliente (obrigatório), até 100 caracteres
    nome = Column(String(100), nullable=False)

    # Telefone do cliente (opcional), até 20 caracteres
    telefone = Column(String(20))

    # E-mail do cliente (obrigatório), até 100 caracteres
    email = Column(String(100), nullable=False)

    # Data de cadastro do cliente, preenchida automaticamente com a data e hora atual
    data_cadastro = Column(DateTime(timezone=True), server_default=func.now())

    # Observações gerais sobre o cliente (opcional)
    observacao = Column(Text)

    # Chave estrangeira que referencia o ID de um carro na tabela "carro"
    # Representa o carro que o cliente tem interesse (opcional)
    carro_interesse = Column(Integer, ForeignKey("carro.id"), nullable=True)
