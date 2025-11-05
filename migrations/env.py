from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
from app.core.database import Base  # Base de todos os modelos

# Importa explicitamente todos os modelos
from app.models.tipo_venda import TipoVenda
from app.models.venda import Venda
from app.models.cliente import Cliente
from app.models.usuario import Usuario
from app.models.produto import Produto
from app.models.carro import Carro
from app.models.loja import Loja
from app.models.loja_usuario import LojaUsuario
from app.models.categoria_produto import CategoriaProduto
from app.models.estoque_produto import EstoqueProduto
from app.models.rede_social import RedeSocial
from app.models.telefone_cadastrado import TelefoneCadastrado
from app.models.loja_rede_social import LojaRedeSocial
from app.models.lojas_telefones import LojaTelefone
from app.models.venda_produto import VendaProduto
from app.models.venda_carro import VendaCarro
from app.models.galeria_carro import GaleriaCarro
from app.models.atributos_carro import AtributosCarro

print("Tabelas registradas no metadata:")
print(Base.metadata.tables.keys())

config = context.config
fileConfig(config.config_file_name)
target_metadata = Base.metadata


def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")
    context.configure(url=url, target_metadata=target_metadata, literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix='sqlalchemy.',
        poolclass=pool.NullPool
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
