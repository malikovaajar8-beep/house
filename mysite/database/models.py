from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Text, ForeignKey, DateTime, Enum
from typing import Optional, List
from datetime import datetime
from enum import Enum as PyEnum

class RoleChoices(str, PyEnum):
    buyer = 'buyer'
    seller = 'seller'


class PropertyTypeChoices(str, PyEnum):
    apartment = 'apartment'
    house = 'house'
    land = 'land'
    commercial = 'commercial'


class ConditionChoices(str, PyEnum):
    new = 'new'
    used = 'used'
    needs_repair = 'needs_repair'


class Region(Base):
    __tablename__ = 'region'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

    cities: Mapped[List['City']] = relationship(back_populates='region', cascade='all, delete-orphan')


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(primary_key=True)
    region_id: Mapped[int] = mapped_column(ForeignKey('region.id'))
    name: Mapped[str] = mapped_column(String(100))

    region: Mapped['Region'] = relationship(back_populates='cities')
    properties: Mapped[List['Property']] = relationship(back_populates='city', cascade='all, delete-orphan')


class UserProfile(Base):
    __tablename__ = 'user_profile'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(150), unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)

    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices, create_constraint=False),
                                              default=RoleChoices.buyer)

    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    # Добавь эту строку, чтобы исправить ошибку:
    tokens: Mapped[List['RefreshToken']] = relationship(back_populates='token_user', cascade='all, delete-orphan')

    properties: Mapped[List['Property']] = relationship(back_populates='seller', cascade='all, delete-orphan')
    reviews_written: Mapped[List['Review']] = relationship(back_populates='author',
                                                          foreign_keys='Review.author_id')
    reviews_received: Mapped[List['Review']] = relationship(back_populates='seller',
                                                           foreign_keys='Review.seller_id')



class Property(Base):
    __tablename__ = 'property'

    id: Mapped[int] = mapped_column(primary_key=True)

    seller_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))

    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text)

    property_type: Mapped[PropertyTypeChoices] = mapped_column(
        Enum(PropertyTypeChoices, create_constraint=False)
    )

    address: Mapped[str] = mapped_column(String(255))

    price: Mapped[int] = mapped_column(Integer)
    area: Mapped[int] = mapped_column(Integer)

    rooms: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)

    condition: Mapped[ConditionChoices] = mapped_column(
        Enum(ConditionChoices, create_constraint=False)
    )

    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    seller: Mapped['UserProfile'] = relationship(back_populates='properties')
    city: Mapped['City'] = relationship(back_populates='properties')

    images: Mapped[List['PropertyImage']] = relationship(
        back_populates='property',
        cascade='all, delete-orphan'
    )

class PropertyImage(Base):
    __tablename__ = 'property_image'

    id: Mapped[int] = mapped_column(primary_key=True)
    property_id: Mapped[int] = mapped_column(ForeignKey('property.id'))
    image: Mapped[str] = mapped_column(String)

    property: Mapped['Property'] = relationship(back_populates='images')


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(primary_key=True)

    author_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    seller_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))

    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(Text)

    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    author: Mapped['UserProfile'] = relationship(
        back_populates='reviews_written',
        foreign_keys=[author_id]
    )

    seller: Mapped['UserProfile'] = relationship(
        back_populates='reviews_received',
        foreign_keys=[seller_id]
    )

class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user_profile.id'))
    token_user: Mapped["UserProfile"] = relationship(back_populates='tokens')
    token: Mapped[str] = mapped_column(String)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)