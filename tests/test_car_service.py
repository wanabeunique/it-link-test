from datetime import datetime, timezone
from decimal import Decimal
from unittest.mock import AsyncMock, Mock

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.car_repo import CarRepository
from app.schemas.car import CarCreate, CarOptionCreate
from app.services.car_service import CarService


@pytest.fixture
def repo_mock():
    return Mock(spec=CarRepository)


@pytest.fixture
def service(repo_mock):
    return CarService(repo_mock)


@pytest.mark.asyncio
async def test_create_car_without_options(service, repo_mock):
    data = CarCreate(
        title="Toyota Camry",
        description="Хорошее состояние",
        price=Decimal("15000.00"),
        photo_url="https://example.com/photo.jpg",
        contacts="+79991234567",
    )

    mock_car = Mock()
    mock_car.id = 1
    mock_car.title = data.title
    mock_car.description = data.description
    mock_car.price = data.price
    mock_car.photo_url = data.photo_url
    mock_car.contacts = data.contacts
    mock_car.created_at = datetime.now(timezone.utc)
    mock_car.option = None
    repo_mock.create = AsyncMock(return_value=mock_car)

    result = await service.create(data)

    repo_mock.create.assert_awaited_once_with(data)
    assert result.id == 1
    assert result.title == "Toyota Camry"
    assert result.option is None


@pytest.mark.asyncio
async def test_create_car_with_options(service, repo_mock):
    data = CarCreate(
        title="BMW X5",
        description="Пробег 50000 км",
        price=Decimal("45000.00"),
        photo_url="https://example.com/bmw.jpg",
        contacts="+79997654321",
        options=CarOptionCreate(
            brand="BMW",
            model="X5",
            year=2022,
            body="SUV",
            mileage=50000,
        ),
    )

    mock_option = Mock()
    mock_option.id = 1
    mock_option.brand = "BMW"
    mock_option.model = "X5"
    mock_option.year = 2022
    mock_option.body = "SUV"
    mock_option.mileage = 50000

    mock_car = Mock()
    mock_car.id = 1
    mock_car.title = data.title
    mock_car.description = data.description
    mock_car.price = data.price
    mock_car.photo_url = data.photo_url
    mock_car.contacts = data.contacts
    mock_car.created_at = datetime.now(timezone.utc)
    mock_car.option = mock_option
    repo_mock.create = AsyncMock(return_value=mock_car)

    result = await service.create(data)

    repo_mock.create.assert_awaited_once_with(data)
    assert result.id == 1
    assert result.title == "BMW X5"
    assert result.option is not None
    assert result.option.brand == "BMW"
    assert result.option.year == 2022
