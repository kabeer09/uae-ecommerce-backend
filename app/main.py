from datetime import time
import time
from sqlalchemy import text
import os
from fastapi import FastAPI # type: ignore
from app.api.auth import router as auth_router
from app.api.product import router as product_router
from app.api.order import router as order_router
from app.api.user import router as user_router
from app.db.database import Base, engine
from fastapi.security import HTTPBearer # type: ignore
from app.models.user import User
from app.models.product import Product
from app.models.order import Order
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer # type: ignore


app = FastAPI()


security = HTTPBearer()

@app.on_event("startup")
def startup():

    for i in range(20):
        try:
            with engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            print("Database connected!")
            break

        except Exception as e:
            print(f"Waiting for database... {e}")
            time.sleep(3) # type: ignore

    Base.metadata.create_all(bind=engine)

app.include_router(auth_router)
app.include_router(product_router)
app.include_router(order_router)
app.include_router(user_router)


@app.get("/")
def home():
    return {"message": "API Running"}