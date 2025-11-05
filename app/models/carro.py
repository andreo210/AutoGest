# Importa os tipos de coluna e relacionamento usados na definição da tabela
from sqlalchemy import Column, Integer, String, Text, Boolean, Date, ForeignKey
from sqlalchemy.orm import relationship

# Importa a classe Base que serve como base para os modelos ORM
from app.core.database                         import Base


# Define a classe Carro como um modelo ORM que representa a tabela "carro" no banco de dados
class Carro(Base):
    # Nome da tabela no banco de dados
    __tablename__ = "carro"

    # Coluna 'id' como chave primária, com incremento automático
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Nome do carro (obrigatório)
    nome = Column(String(255), nullable=False)

    # Descrição detalhada do carro (opcional)
    descricao = Column(Text)

    # Preço atual do carro (opcional)
    preco = Column(String(20))

    # Preço original ou novo (opcional)
    preco_novo = Column(String(20))

    # Caminho ou URL da imagem principal do carro (opcional)
    img_src = Column(Text)

    # Informações adicionais sobre o carro (opcional)
    info_adicionais = Column(Text)

    # Ano de fabricação do carro (opcional)
    ano = Column(Integer)

    # Quilometragem do carro (opcional)
    km = Column(String(10))

    # Indica se o carro é usado (padrão: False)
    usado = Column(Boolean, default=False)

    # Indica se o carro é automático (padrão: False)
    automatico = Column(Boolean, default=False)

    # Indica se o carro já foi vendido (padrão: False)
    vendido = Column(Boolean, default=False)

    # Valor pelo qual o carro foi vendido (opcional)
    valor_venda = Column(String(20))

    # Valor de compra do carro (opcional)
    valor_compra = Column(String(20))

    # Data da venda do carro (opcional)
    data_venda = Column(Date)

    # Indica se o carro está ativo no sistema (padrão: True)
    ativo = Column(Boolean, default=True)

    # Relacionamento com a tabela GaleriaCarro (um carro pode ter várias imagens)
    # cascade="all, delete" garante que as imagens sejam apagadas junto com o carro
    galeria = relationship("GaleriaCarro", back_populates="carro", uselist=False, cascade="all, delete")

    # Relacionamento com a tabela AtributosCarro (um carro pode ter vários atributos extras)
    atributos = relationship("AtributosCarro", back_populates="carro", uselist=False, cascade="all, delete")
