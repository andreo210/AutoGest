# app/api/loja_rede_social_routes.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.schemas.loja_rede_social_schema import LojaRedeSocialCreate, LojaRedeSocialRead
from app.services.loja_rede_social_service import LojaRedeSocialService
from app.core.database import get_db

router = APIRouter(prefix="/loja_rede_social", tags=["LojaRedeSocial"])


@router.post("/", response_model=LojaRedeSocialRead)
def associar(loja_rede: LojaRedeSocialCreate, db: Session = Depends(get_db)):
    service = LojaRedeSocialService(db)
    return service.associar(loja_rede.loja_id, loja_rede.rede_social_id)


@router.get("/", response_model=List[LojaRedeSocialRead])
def listar(db: Session = Depends(get_db)):
    service = LojaRedeSocialService(db)
    return service.listar()


@router.delete("/", response_model=LojaRedeSocialRead)
def remover(loja_rede: LojaRedeSocialCreate, db: Session = Depends(get_db)):
    service = LojaRedeSocialService(db)
    return service.remover(loja_rede.loja_id, loja_rede.rede_social_id)
