# app/api/loja_usuario_routes.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.schemas.loja_usuario_schema import LojaUsuarioCreate, LojaUsuarioRead
from app.services.loja_usuario_service import LojaUsuarioService
from app.core.database import get_db

router = APIRouter(prefix="/loja_usuario", tags=["LojaUsuario"])


@router.post("/", response_model=LojaUsuarioRead)
def associar(loja_usuario: LojaUsuarioCreate, db: Session = Depends(get_db)):
    service = LojaUsuarioService(db)    
    return service.associar(loja_usuario.loja_id, loja_usuario.usuario_id)


@router.get("/", response_model=List[LojaUsuarioRead])
def listar(db: Session = Depends(get_db)):
    service = LojaUsuarioService(db)
    return service.listar()


@router.delete("/", response_model=LojaUsuarioRead)
def remover(loja_usuario: LojaUsuarioCreate, db: Session = Depends(get_db)):
    service = LojaUsuarioService(db)
    return service.remover(loja_usuario.loja_id, loja_usuario.usuario_id)
