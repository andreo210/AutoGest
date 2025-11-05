# app/api/usuario_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.usuario_schema import UsuarioCreate, UsuarioRead
from app.services.usuario_service import UsuarioService
from app.core.database import get_db

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])


@router.post("/", response_model=UsuarioRead)
def criar(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    return service.criar(usuario.dict())


@router.get("/", response_model=List[UsuarioRead])
def listar(db: Session = Depends(get_db)):
    service = UsuarioService(db)
    return service.listar()


@router.get("/{usuario_id}", response_model=UsuarioRead)
def buscar(usuario_id: int, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    try:
        return service.buscar(usuario_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{usuario_id}", response_model=UsuarioRead)
def deletar(usuario_id: int, db: Session = Depends(get_db)):
    service = UsuarioService(db)
    return service.deletar(usuario_id)
