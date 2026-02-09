
from fastapi import FastAPI
import database
from order import order_router
from auth_routes import auth_router
from fastapi_jwt_auth import AuthJWT
from pydantic import BaseSettings
from database import engine
from models import Base

Base.metadata.create_all(bind=engine)



app = FastAPI()


class Settings(BaseSettings):
    authjwt_secret_key: str = "YOUR_SUPER_SECRET_KEY"
    authjwt_access_token_expires: int = 3600
    authjwt_refresh_token_expires: int = 86400


@AuthJWT.load_config  # type: ignore[arg-type]
def get_config():
    return Settings()


app.include_router(auth_router)
app.include_router(order_router)
