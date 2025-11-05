# app/api/cliente_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.cliente_schema import ClienteCreate, ClienteRead
from app.services.cliente_service import ClienteService
from app.core.database import get_db

router = APIRouter(prefix="/clientes", tags=["Clientes"])


@router.post("/", response_model=ClienteRead)
def criar_cliente(cliente: ClienteCreate, db: Session = Depends(get_db)):
    service = ClienteService(db)
    return service.criar_cliente(cliente.dict())


@router.get("/", response_model=List[ClienteRead])
def listar_clientes(db: Session = Depends(get_db)):
    service = ClienteService(db)
    return service.listar_clientes()


@router.get("/{cliente_id}", response_model=ClienteRead)
def buscar_cliente(cliente_id: int, db: Session = Depends(get_db)):
    service = ClienteService(db)
    try:
        return service.buscar_cliente(cliente_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{cliente_id}", response_model=ClienteRead)
def deletar_cliente(cliente_id: int, db: Session = Depends(get_db)):
    service = ClienteService(db)
    return service.deletar_cliente(cliente_id)
