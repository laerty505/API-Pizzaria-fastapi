from fastapi import FastAPI
from passlib.context import CryptContext



app = FastAPI()

from auth_routes import auth_router
from order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router)

#Para rodar executar no terminal: uvicorn main:app --reload