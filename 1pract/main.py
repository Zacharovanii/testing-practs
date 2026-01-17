from fastapi import FastAPI
from loguru import logger
import uvicorn

def run_main():
    app = FastAPI()
    logger.info("Startup")
    return app


if __name__ == '__main__':
    uvicorn.run("main:run_main", factory=True)