# app/api/loja_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.loja_schema import LojaCreate, LojaRead
from app.services.loja_service import LojaService
from app.core.database import get_db

router = APIRouter(prefix="/lojas", tags=["Lojas"])


@router.post("/", response_model=LojaRead)
def criar_loja(loja: LojaCreate, db: Session = Depends(get_db)):
    service = LojaService(db)
    return service.criar_loja(loja.dict())


@router.get("/", response_model=List[LojaRead])
def listar_lojas(db: Session = Depends(get_db)):
    service = LojaService(db)
    return service.listar_lojas()


@router.get("/{loja_id}", response_model=LojaRead)
def buscar_loja(loja_id: int, db: Session = Depends(get_db)):
    service = LojaService(db)
    try:
        return service.buscar_loja(loja_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{loja_id}", response_model=LojaRead)
def deletar_loja(loja_id: int, db: Session = Depends(get_db)):
    service = LojaService(db)
    return service.deletar_loja(loja_id)
