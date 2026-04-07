from fastapi import FastAPI
import uvicorn
from mysite.api import (
    auth, user, region, city,
    property, property_image, review, predict_price
)
from mysite.admin.setup import setup_admin

house_app = FastAPI(title="House FastAPI")


house_app.include_router(auth.auth_router)
house_app.include_router(user.user_router)
house_app.include_router(region.region_router)
house_app.include_router(city.city_router)
house_app.include_router(property.property_router)
house_app.include_router(property_image.property_image_router)
house_app.include_router(review.review_router)
house_app.include_router(predict_price.predict_router)


setup_admin(house_app)

if __name__ == '__main__':
    uvicorn.run(house_app, host ="127.0.0.1", port=8000)