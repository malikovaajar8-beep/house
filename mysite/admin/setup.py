from fastapi import FastAPI
from sqladmin import Admin
from mysite.database.db import engine
from .views import (
    UserProfileAdmin,
    RegionAdmin,
    CityAdmin,
    PropertyAdmin,
    PropertyImageAdmin,
    ReviewAdmin
)


def setup_admin(app: FastAPI):
    admin = Admin(app, engine)

    admin.add_view(UserProfileAdmin)
    admin.add_view(RegionAdmin)
    admin.add_view(CityAdmin)
    admin.add_view(PropertyAdmin)
    admin.add_view(PropertyImageAdmin)
    admin.add_view(ReviewAdmin)