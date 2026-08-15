from fastapi import FastAPI

from database import Base, engine

from models.user import User

from routers.auth import router as auth_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Student Authentication API"
)


app.include_router(auth_router)