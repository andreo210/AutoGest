# Importa os tipos de coluna usados na definição da tabela
from sqlalchemy import Column, Integer, String, Boolean

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe TelefoneCadastrado como um modelo ORM que representa a tabela "telefones_cadastrados" no banco de dados
class TelefoneCadastrado(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "telefones_cadastrados"

    # Coluna 'id' como chave primária, com incremento automático
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Número de telefone cadastrado (obrigatório), até 20 caracteres
    telefone = Column(String(20), nullable=False)

    # Indica se o número possui WhatsApp (padrão: False)
    whatsapp = Column(Boolean, default=False)

    # Indica se este número é o principal para contato (padrão: False)
    principal = Column(Boolean, default=False)
