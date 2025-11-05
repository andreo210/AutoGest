# app/api/venda_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.venda_schema import VendaCreate, VendaRead
from app.services.venda_service import VendaService
from app.core.database import get_db

router = APIRouter(prefix="/vendas", tags=["Vendas"])


@router.post("/", response_model=VendaRead)
def criar_venda(venda: VendaCreate, db: Session = Depends(get_db)):
    service = VendaService(db)
    return service.criar_venda(
        cliente_id=venda.cliente_id,
        tipo_venda_id=venda.tipo_venda_id,
        usuario_id=venda.usuario_id,
        produtos_ids=venda.produtos_ids,
        carros_ids=venda.carros_ids,
        observacao=venda.observacao
    )


@router.get("/", response_model=List[VendaRead])
def listar_vendas(db: Session = Depends(get_db)):
    service = VendaService(db)
    return service.listar_vendas()


@router.get("/{venda_id}", response_model=VendaRead)
def buscar_venda(venda_id: int, db: Session = Depends(get_db)):
    service = VendaService(db)
    try:
        return service.buscar_venda(venda_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{venda_id}", response_model=VendaRead)
def deletar_venda(venda_id: int, db: Session = Depends(get_db)):
    service = VendaService(db)
    return service.deletar_venda(venda_id)
