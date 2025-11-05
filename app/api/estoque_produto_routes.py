# app/api/estoque_produto_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.estoque_produto_schema import EstoqueProdutoCreate, EstoqueProdutoRead
from app.services.estoque_produto_service import EstoqueProdutoService
from app.core.database import get_db

router = APIRouter(prefix="/estoque_produto", tags=["EstoqueProduto"])


@router.post("/", response_model=EstoqueProdutoRead)
def criar(estoque: EstoqueProdutoCreate, db: Session = Depends(get_db)):
    service = EstoqueProdutoService(db)
    return service.adicionar(estoque.dict())


@router.get("/", response_model=List[EstoqueProdutoRead])
def listar(db: Session = Depends(get_db)):
    service = EstoqueProdutoService(db)
    return service.listar()


@router.get("/{estoque_id}", response_model=EstoqueProdutoRead)
def buscar(estoque_id: int, db: Session = Depends(get_db)):
    service = EstoqueProdutoService(db)
    try:
        return service.buscar(estoque_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{estoque_id}", response_model=EstoqueProdutoRead)
def deletar(estoque_id: int, db: Session = Depends(get_db)):
    service = EstoqueProdutoService(db)
    return service.deletar(estoque_id)
