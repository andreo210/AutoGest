# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import das rotas
from app.api.carro_routes import router as carro_router
from app.api.produto_routes import router as produto_router
from app.api.categoria_produto_routes import router as categoria_produto_router
from app.api.cliente_routes import router as cliente_router
from app.api.loja_routes import router as loja_router
from app.api.venda_routes import router as venda_router
from app.api.usuario_routes import router as usuario_router
from app.api.estoque_produto_routes import router as estoque_produto_router
from app.api.redes_sociais_routes import router as redes_sociais_router
from app.api.telefones_routes import router as telefones_router
from app.api.loja_usuario_routes import router as loja_usuario_router
from app.api.loja_telefone_routes import router as loja_telefone_router
from app.api.loja_rede_social_routes import router as loja_rede_social_router
from app.api.venda_produto_routes import router as venda_produto_router
from app.api.venda_carro_routes import router as venda_carro_router

# Inicializa FastAPI
app = FastAPI(
    title="Gestor Auto API",
    description="API para gerenciamento de carros, produtos, vendas e lojas",
    version="1.0.0"
)

# Configura CORS (se precisar, ex.: frontend em outro domínio)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Ajuste para domínios específicos em produção
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Inclui todas as rotas
app.include_router(carro_router)
app.include_router(categoria_produto_router)
app.include_router(produto_router)
app.include_router(cliente_router)
app.include_router(loja_router)
app.include_router(venda_router)
app.include_router(usuario_router)
app.include_router(estoque_produto_router)
app.include_router(redes_sociais_router)
app.include_router(telefones_router)
app.include_router(loja_usuario_router)
app.include_router(loja_telefone_router)
app.include_router(loja_rede_social_router)
app.include_router(venda_produto_router)
app.include_router(venda_carro_router)


# Rota raiz
@app.get("/")
def root():
    return {"message": "Bem-vindo à API do Gestor Auto"}
