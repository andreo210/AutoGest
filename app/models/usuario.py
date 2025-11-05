# Importa os tipos de coluna que serão usados na definição da tabela
from sqlalchemy import Column, Integer, String, Text

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe Usuario como um modelo ORM que representa a tabela "usuario" no banco de dados
class Usuario(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "usuario"

    # Coluna 'id' como chave primária, com incremento automático
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Coluna 'nome' do tipo String com até 100 caracteres, obrigatória (nullable=False)
    nome = Column(String(100), nullable=False)

    # Coluna 'senha' do tipo Text, usada para armazenar senhas (também obrigatória)
    senha = Column(Text, nullable=False)

    # Coluna 'tipo_usuario' do tipo String com até 50 caracteres, obrigatória
    # Pode ser usada para diferenciar perfis (ex: "admin", "cliente", "prestador")
    tipo_usuario = Column(String(50), nullable=False)
