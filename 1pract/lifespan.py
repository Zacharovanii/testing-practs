from contextlib import asynccontextmanager

from fastapi import FastAPI
from loguru import logger

from db.base import Base
from db.helper import db_helper


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application lifespan begin")
    async with db_helper.engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    await db_helper.dispose()
    logger.info("Application lifespan end")
