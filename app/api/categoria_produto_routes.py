# app/api/produto_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.categoria_produto_schema import CategoriaProdutoCreate, CategoriaProdutoRead
from app.services.categoria_produto_service import CategoriaProdutoService
from app.core.database import get_db

router = APIRouter(prefix="/CategoriaProdutos", tags=["CategoriaProdutos"])


@router.post("/", response_model=CategoriaProdutoRead)
def criar_produto(produto: CategoriaProdutoCreate, db: Session = Depends(get_db)):
    service = CategoriaProdutoService(db)    
    return service.criar_produto(produto.dict())


@router.get("/", response_model=List[CategoriaProdutoRead])
def listar_produtos(db: Session = Depends(get_db)):
    service = CategoriaProdutoService(db)
    return service.listar_produtos()


@router.get("/{produto_id}", response_model=CategoriaProdutoRead)
def buscar_produto(produto_id: int, db: Session = Depends(get_db)):
    service = CategoriaProdutoService(db)
    try:
        return service.buscar_produto(produto_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{produto_id}", response_model=CategoriaProdutoRead)
def deletar_produto(produto_id: int, db: Session = Depends(get_db)):
    service = CategoriaProdutoService(db)
    return service.deletar_produto(produto_id)
