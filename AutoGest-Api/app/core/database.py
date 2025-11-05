# Importa a função create_engine para criar a conexão com o banco de dados
from sqlalchemy import create_engine
# Importa sessionmaker para criar sessões de acesso ao banco
# Importa declarative_base para definir a base das classes ORM (mapeamento objeto-relacional)
from sqlalchemy.orm import sessionmaker, declarative_base


# Define a URL de conexão com o banco de dados MySQL usando o driver pymysql
# Formato: "dialeto+driver://usuário:senha@host/nome_do_banco"
DATABASE_URL = "mysql+pymysql://root:admin@10.0.0.135/Gestor_Auto"

# Cria o motor de conexão com o banco de dados
# echo=True exibe os comandos SQL executados no terminal (útil para debug)
engine = create_engine(DATABASE_URL, echo=True)

# Cria uma fábrica de sessões para interagir com o banco
# autocommit=False: exige commit manual para salvar alterações
# autoflush=False: evita que dados sejam enviados automaticamente ao banco antes do commit
# bind=engine: vincula a sessão ao motor de conexão criado
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Cria a classe base para definição dos modelos ORM
# Todas as classes de tabelas devem herdar de Base
Base = declarative_base()


# Função get_db para injetar sessão nas rotas
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()