import uvicorn
from fastapi import FastAPI
from loguru import logger
from core import setup_logging
from db.helper import db_helper
from db.base import Base
from api import api_router
from exceptions import init_handlers
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application lifespan begin")
    async with db_helper.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    logger.info("Application lifespan end")


def run_main():
    app = FastAPI(lifespan=lifespan)
    setup_logging()

    app.include_router(api_router)
    init_handlers(app)

    return app


if __name__ == "__main__":
    uvicorn.run("main:run_main", factory=True)
