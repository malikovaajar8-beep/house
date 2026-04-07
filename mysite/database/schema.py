from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from .models import RoleChoices, PropertyTypeChoices, ConditionChoices


class RegionInputSchema(BaseModel):
    name: str


class RegionOutSchema(BaseModel):
    id: int
    name: str


class CityInputSchema(BaseModel):
    region_id: int
    name: str


class CityOutSchema(BaseModel):
    id: int
    region_id: int
    name: str


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    phone_number: Optional[str]
    role: RoleChoices

class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    phone_number: Optional[str]
    role: RoleChoices
    date_registered: datetime

class UserLoginSchema(BaseModel):
    username: str
    password: str


class PropertyInputSchema(BaseModel):
    seller_id: int
    city_id: int

    title: str
    description: str

    property_type: PropertyTypeChoices
    address: str

    price: int
    area: int

    rooms: Optional[int]
    condition: ConditionChoices


class PropertyOutSchema(BaseModel):
    id: int
    seller_id: int
    city_id: int

    title: str
    description: str

    property_type: PropertyTypeChoices
    address: str

    price: int
    area: int

    rooms: Optional[int]
    condition: ConditionChoices

    created_date: datetime


class PropertyImageInputSchema(BaseModel):
    property_id: int
    image: str


class PropertyImageOutSchema(BaseModel):
    id: int
    property_id: int
    image: str


class ReviewInputSchema(BaseModel):
    author_id: int
    seller_id: int
    rating: int
    comment: str


class ReviewOutSchema(BaseModel):
    id: int
    author_id: int
    seller_id: int
    rating: int
    comment: str
    created_date: datetime

class HouseSchema(BaseModel):
    GrLivArea: int
    YearBuilt: int
    GarageCars: int
    TotalBsmtSF: int
    FullBath: int
    OverallQual: int
    Neighborhood: str