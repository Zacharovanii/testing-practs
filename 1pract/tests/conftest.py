import pytest
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from sqlalchemy.pool import StaticPool

from db.base import Base
from db.helper import db_helper
from main import run_main

# Важно импортировать чтобы sqla увидела таблицу
from db.users import UserORM

# Настройка тестовой БД в памяти
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"

engine_test = create_async_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,  # Пул держит соединение открытым
)
TestingSessionLocal = async_sessionmaker(bind=engine_test, expire_on_commit=False)


# Фикстура подготовки таблиц
@pytest.fixture(scope="session", autouse=True)
async def init_db():
    """Создает таблицы перед началом тестов модуля и удаляет после."""
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine_test.dispose()


# Фикстура клиента
@pytest.fixture(scope="session")
def client():
    # Отключаем логирование библиотек перед запуском приложения
    import logging

    # Убираем спам от httpx и uvicorn, оставляя только WARNING и выше
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("uvicorn").setLevel(logging.WARNING)

    app = run_main(init_log=False)

    async def override_session_getter():
        async with TestingSessionLocal() as session:
            yield session

    app.dependency_overrides[db_helper.session_getter] = override_session_getter
    with TestClient(app) as c:
        yield c
