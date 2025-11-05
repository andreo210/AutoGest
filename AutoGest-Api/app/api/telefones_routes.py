# app/api/telefones_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.telefone_schema import TelefoneCreate, TelefoneRead
from app.services.telefones_cadastrados_service import TelefonesCadastradosService
from app.core.database import get_db

router = APIRouter(prefix="/telefones", tags=["TelefonesCadastrados"])


@router.post("/", response_model=TelefoneRead)
def criar(tel: TelefoneCreate, db: Session = Depends(get_db)):
    service = TelefonesCadastradosService(db)
    return service.criar(tel.dict())


@router.get("/", response_model=List[TelefoneRead])
def listar(db: Session = Depends(get_db)):
    service = TelefonesCadastradosService(db)
    return service.listar()


@router.get("/{telefone_id}", response_model=TelefoneRead)
def buscar(telefone_id: int, db: Session = Depends(get_db)):
    service = TelefonesCadastradosService(db)
    try:
        return service.buscar(telefone_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{telefone_id}", response_model=TelefoneRead)
def deletar(telefone_id: int, db: Session = Depends(get_db)):
    service = TelefonesCadastradosService(db)
    return service.deletar(telefone_id)
