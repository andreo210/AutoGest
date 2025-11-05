# app/api/produto_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.produto_schema import ProdutoCreate, ProdutoRead
from app.services.produto_service import ProdutoService
from app.core.database import get_db

router = APIRouter(prefix="/produtos", tags=["Produtos"])


@router.post("/", response_model=ProdutoRead)
def criar_produto(produto: ProdutoCreate, db: Session = Depends(get_db)):
    service = ProdutoService(db)    
    return service.criar_produto(produto.dict())


@router.get("/", response_model=List[ProdutoRead])
def listar_produtos(db: Session = Depends(get_db)):
    service = ProdutoService(db)
    return service.listar_produtos()


@router.get("/{produto_id}", response_model=ProdutoRead)
def buscar_produto(produto_id: int, db: Session = Depends(get_db)):
    service = ProdutoService(db)
    try:
        return service.buscar_produto(produto_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{produto_id}", response_model=ProdutoRead)
def deletar_produto(produto_id: int, db: Session = Depends(get_db)):
    service = ProdutoService(db)
    return service.deletar_produto(produto_id)
