# Importa os tipos de coluna que serão usados na definição da tabela
from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.dialects.mysql import YEAR
# Importa a classe Base que serve como base para os modelos ORM
from app.core.database import Base


# Define a classe Loja como um modelo ORM que representa a tabela "loja" no banco de dados
class Loja(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "loja"

    # Coluna 'id' como chave primária, com incremento automático
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Coluna 'nome' do tipo String com até 100 caracteres, obrigatória
    nome = Column(String(100), nullable=False)

    # Coluna 'endereco' do tipo String com até 255 caracteres, obrigatória
    endereco = Column(String(255), nullable=False)

    # Coluna 'telefone' do tipo String com até 20 caracteres, opcional
    telefone = Column(String(20))

    # Coluna 'email' do tipo String com até 100 caracteres, opcional
    email = Column(String(100))

    # Coluna 'fundacao' do tipo String com 4 caracteres (ex: "2020"), opcional
    fundacao = Column(String(4))

    # Coluna 'cnpj' do tipo String com até 20 caracteres, opcional
    cnpj = Column(String(20))

    # Coluna 'descricao' do tipo Text, usada para descrever a loja, opcional
    descricao = Column(Text)

    # Coluna 'banner' do tipo Text, usada para armazenar o caminho ou URL da imagem de banner, opcional
    banner = Column(Text)

    # Coluna 'img_fachada' do tipo Text, usada para armazenar a imagem da fachada da loja, opcional
    img_fachada = Column(Text)

    # Coluna 'logo' do tipo Text, usada para armazenar a imagem da logomarca da loja, opcional
    logo = Column(Text)
