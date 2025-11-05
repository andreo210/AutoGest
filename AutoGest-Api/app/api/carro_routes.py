# app/api/carro_routes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.schemas.carro_schema import CarroCreate, CarroRead
from app.services.carro_service import CarroService
from app.core.database import get_db

router = APIRouter(prefix="/carros", tags=["Carros"])


@router.post("/", response_model=CarroRead)
def criar_carro(carro: CarroCreate, db: Session = Depends(get_db)):
    service = CarroService(db)
    return service.criar_carro(carro.dict())


@router.get("/", response_model=List[CarroRead])
def listar_carros(db: Session = Depends(get_db)):
    service = CarroService(db)
    carro = service.listar_carros()
    return carro


@router.get("/{carro_id}", response_model=CarroRead)
def buscar_carro(carro_id: int, db: Session = Depends(get_db)):
    service = CarroService(db)
    try:
        return service.buscar_carro(carro_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{carro_id}", response_model=CarroRead)
def deletar_carro(carro_id: int, db: Session = Depends(get_db)):
    service = CarroService(db)
    return service.deletar_carro(carro_id)
