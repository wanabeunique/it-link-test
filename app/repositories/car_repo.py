from typing import Optional

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.db.models import Car, CarOption
from app.schemas.car import CarCreate, CarOptionCreate


class CarRepository:
    def __init__(self, session: AsyncSession):
        self._session = session

    async def create(
        self, data: CarCreate
    ) -> Car:
        car = Car(
            title=data.title,
            description=data.description,
            price=data.price,
            photo_url=data.photo_url,
            contacts=data.contacts,
        )
        self._session.add(car)
        await self._session.flush()

        if data.options is not None:
            opt = data.options
            car_option = CarOption(
                car_id=car.id,
                brand=opt.brand,
                model=opt.model,
                year=opt.year,
                body=opt.body,
                mileage=opt.mileage,
            )
            self._session.add(car_option)

        await self._session.commit()
        await self._session.refresh(car, attribute_names=["option"])
        return car

    async def get_by_id(self, car_id: int) -> Optional[Car]:
        stmt = (
            select(Car)
            .options(selectinload(Car.option))
            .where(Car.id == car_id)
        )
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def list_paginated(self, page: int, page_size: int) -> tuple[list[Car], int]:
        count_stmt = select(func.count(Car.id))
        total = (await self._session.execute(count_stmt)).scalar_one()

        offset = (page - 1) * page_size
        stmt = (
            select(Car)
            .options(selectinload(Car.option))
            .order_by(Car.id.desc())
            .offset(offset)
            .limit(page_size)
        )
        result = await self._session.execute(stmt)
        items = list(result.scalars().all())
        return items, total
