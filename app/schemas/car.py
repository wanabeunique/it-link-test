from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field


class CarOptionCreate(BaseModel):
    brand: str
    model: str
    year: int
    body: str
    mileage: int


class CarCreate(BaseModel):
    title: str
    description: str
    price: Decimal
    photo_url: str
    contacts: str
    options: Optional[CarOptionCreate] = None
    """
    - options отсутствует или null → характеристики не создаются
    - options = { ... } → все поля обязательны внутри
    """


class CarOptionOut(BaseModel):
    id: int
    brand: str
    model: str
    year: int
    body: str
    mileage: int

    model_config = {"from_attributes": True}


class CarOut(BaseModel):
    id: int
    title: str
    description: str
    price: Decimal
    photo_url: str
    contacts: str
    created_at: datetime
    option: Optional[CarOptionOut] = None

    model_config = {"from_attributes": True}


class CarListOut(BaseModel):
    items: list[CarOut]
    page: int
    page_size: int
    total: int
