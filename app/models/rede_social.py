# Importa os tipos de coluna usados na definição da tabela
from sqlalchemy import Column, Integer, String

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe RedeSocial como um modelo ORM que representa a tabela "redes_sociais" no banco de dados
class RedeSocial(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "redes_sociais"

    # Coluna 'id' como chave primária, com incremento automático
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Nome da rede social (ex: "Instagram", "Facebook", "LinkedIn") — obrigatório
    nome = Column(String(100), nullable=False)

    # URL do perfil ou página da rede social — obrigatório
    url = Column(String(255), nullable=False)

    # Ícone representativo da rede social (ex: nome do arquivo ou classe CSS) — obrigatório
    icone = Column(String(100), nullable=False)
