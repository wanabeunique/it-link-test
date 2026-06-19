from __future__ import annotations

from app.repositories.car_repo import CarRepository
from app.schemas.car import CarCreate, CarListOut, CarOut


class CarService:
    def __init__(self, repo: CarRepository):
        self._repo = repo

    async def create(self, data: CarCreate) -> CarOut:
        car = await self._repo.create(data)
        return CarOut.model_validate(car)

    async def get_by_id(self, car_id: int) -> CarOut | None:
        car = await self._repo.get_by_id(car_id)
        if car is None:
            return None
        return CarOut.model_validate(car)

    async def list_paginated(self, page: int, page_size: int) -> CarListOut:
        items, total = await self._repo.list_paginated(page, page_size)
        return CarListOut(
            items=[CarOut.model_validate(car) for car in items],
            page=page,
            page_size=page_size,
            total=total,
        )
