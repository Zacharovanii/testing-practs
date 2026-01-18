import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core import setup_logging
from api import api_router
from exceptions import init_handlers

from lifespan import lifespan


def run_main(init_log: bool = True):
    app = FastAPI(lifespan=lifespan)
    if init_log:
        setup_logging()

    app.include_router(api_router)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    init_handlers(app)

    return app


if __name__ == "__main__":
    uvicorn.run("main:run_main", factory=True)
