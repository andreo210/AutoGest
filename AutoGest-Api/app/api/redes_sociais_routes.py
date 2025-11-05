# app/api/redes_sociais_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.rede_social_schema import RedeSocialCreate, RedeSocialRead
from app.services.redes_sociais_service import RedesSociaisService
from app.core.database import get_db

router = APIRouter(prefix="/redes_sociais", tags=["RedesSociais"])


@router.post("/", response_model=RedeSocialRead)
def criar(rede: RedeSocialCreate, db: Session = Depends(get_db)):
    service = RedesSociaisService(db)
    return service.criar(rede.dict())


@router.get("/", response_model=List[RedeSocialRead])
def listar(db: Session = Depends(get_db)):
    service = RedesSociaisService(db)
    return service.listar()


@router.get("/{rede_id}", response_model=RedeSocialRead)
def buscar(rede_id: int, db: Session = Depends(get_db)):
    service = RedesSociaisService(db)
    try:
        return service.buscar(rede_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{rede_id}", response_model=RedeSocialRead)
def deletar(rede_id: int, db: Session = Depends(get_db)):
    service = RedesSociaisService(db)
    return service.deletar(rede_id)
