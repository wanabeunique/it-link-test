from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import async_session_factory
from app.repositories.car_repo import CarRepository
from app.services.car_service import CarService


async def get_session() -> AsyncSession:
    async with async_session_factory() as session:
        yield session


async def get_car_service(session: AsyncSession = Depends(get_session)) -> CarService:
    repo = CarRepository(session)
    return CarService(repo)
