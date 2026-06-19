from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_car_service
from app.config import settings
from app.schemas.car import CarCreate, CarListOut, CarOut
from app.services.car_service import CarService

router = APIRouter(prefix="/car", tags=["car"])


@router.post("/create", response_model=CarOut, status_code=status.HTTP_201_CREATED)
async def create_car(
    body: CarCreate,
    service: CarService = Depends(get_car_service),
):
    return await service.create(body)


@router.get("/list", response_model=CarListOut)
async def list_cars(
    page: int = 1,
    service: CarService = Depends(get_car_service),
):
    return await service.list_paginated(page, settings.page_size)


@router.get("/{car_id}", response_model=CarOut)
async def get_car(
    car_id: int,
    service: CarService = Depends(get_car_service),
):
    car = await service.get_by_id(car_id)
    if car is None:
        raise HTTPException(status_code=404, detail="Car not found")
    return car
