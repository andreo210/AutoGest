# app/api/loja_telefone_routes.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.schemas.loja_telefone_schema import LojaTelefoneCreate, LojaTelefoneRead
from app.services.loja_telefone_service import LojaTelefoneService
from app.core.database import get_db

router = APIRouter(prefix="/loja_telefone", tags=["LojaTelefone"])


@router.post("/", response_model=LojaTelefoneRead)
def associar(loja_telefone: LojaTelefoneCreate, db: Session = Depends(get_db)):
    service = LojaTelefoneService(db)
    return service.associar(loja_telefone.loja_id, loja_telefone.telefone_id)


@router.get("/", response_model=List[LojaTelefoneRead])
def listar(db: Session = Depends(get_db)):
    service = LojaTelefoneService(db)
    return service.listar()


@router.delete("/", response_model=LojaTelefoneRead)
def remover(loja_telefone: LojaTelefoneCreate, db: Session = Depends(get_db)):
    service = LojaTelefoneService(db)
    return service.remover(loja_telefone.loja_id, loja_telefone.telefone_id)
