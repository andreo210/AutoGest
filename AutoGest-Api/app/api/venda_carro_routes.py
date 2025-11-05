# app/api/venda_carro_routes.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.schemas.venda_carro_schema import VendaCarroCreate, VendaCarroRead
from app.services.venda_carro_service import VendaCarroService
from app.core.database import get_db

router = APIRouter(prefix="/venda_carro", tags=["VendaCarro"])


@router.post("/", response_model=VendaCarroRead)
def adicionar(vc: VendaCarroCreate, db: Session = Depends(get_db)):
    service = VendaCarroService(db)
    return service.adicionar(vc.venda_id, vc.carro_id)


@router.get("/", response_model=List[VendaCarroRead])
def listar(db: Session = Depends(get_db)):
    service = VendaCarroService(db)
    return service.listar()


@router.delete("/", response_model=VendaCarroRead)
def remover(vc: VendaCarroCreate, db: Session = Depends(get_db)):
    service = VendaCarroService(db)
    return service.remover(vc.venda_id, vc.carro_id)
