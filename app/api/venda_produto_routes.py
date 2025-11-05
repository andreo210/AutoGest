# app/api/venda_produto_routes.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.schemas.venda_produto_schema import VendaProdutoCreate, VendaProdutoRead
from app.services.venda_produto_service import VendaProdutoService
from app.core.database import get_db

router = APIRouter(prefix="/venda_produto", tags=["VendaProduto"])


@router.post("/", response_model=VendaProdutoRead)
def adicionar(vp: VendaProdutoCreate, db: Session = Depends(get_db)):
    service = VendaProdutoService(db)
    return service.adicionar(vp.venda_id, vp.produto_id, vp.quantidade)


@router.get("/", response_model=List[VendaProdutoRead])
def listar(db: Session = Depends(get_db)):
    service = VendaProdutoService(db)
    return service.listar()


@router.delete("/", response_model=VendaProdutoRead)
def remover(vp: VendaProdutoCreate, db: Session = Depends(get_db)):
    service = VendaProdutoService(db)
    return service.remover(vp.venda_id, vp.produto_id)
