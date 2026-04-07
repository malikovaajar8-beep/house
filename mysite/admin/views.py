from sqladmin import ModelView
from mysite.database.models import (
    UserProfile,
    Region,
    City,
    Property,
    PropertyImage,
    Review
)


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [
        UserProfile.id,
        UserProfile.username,
        UserProfile.email,
        UserProfile.role
    ]


class RegionAdmin(ModelView, model=Region):
    column_list = [
        Region.id,
        Region.name
    ]


class CityAdmin(ModelView, model=City):
    column_list = [
        City.id,
        City.name,
        City.region_id
    ]


class PropertyAdmin(ModelView, model=Property):
    column_list = [
        Property.id,
        Property.title,
        Property.price,
        Property.city_id,
        Property.seller_id
    ]


class PropertyImageAdmin(ModelView, model=PropertyImage):
    column_list = [
        PropertyImage.id,
        PropertyImage.property_id,
        PropertyImage.image
    ]


class ReviewAdmin(ModelView, model=Review):
    column_list = [
        Review.id,
        Review.rating,
        Review.author_id,
        Review.seller_id
    ]