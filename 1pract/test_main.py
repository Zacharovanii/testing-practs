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
@pytest.fixture(scope="module", autouse=True)
async def init_db():
    """Создает таблицы перед началом тестов модуля и удаляет после."""
    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    yield

    async with engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine_test.dispose()


# Фикстура клиента
@pytest.fixture(scope="module")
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


def test_create_user_success(client):
    """Успешное создание пользователя"""
    payload = {
        "username": "new_user",
        "password": "SafePassword123",
        "email": "unique@example.com",
    }
    response = client.post("/api/v1/users/create", json=payload)
    assert response.status_code == 201
    assert response.json()["success"] is True
    assert response.json()["data"]["username"] == "new_user"


def test_create_user_duplicate_username(client):
    """Ошибка: пользователь с таким username уже существует (409)"""
    payload = {
        "username": "new_user",  # Тот же, что в тесте выше
        "password": "AnotherPassword1",
        "email": "different@example.com",
    }
    response = client.post("/api/v1/users/create", json=payload)
    assert response.status_code == 409
    assert response.json()["success"] is False
    assert "username" in response.json()["error"]["message"]


def test_create_user_invalid_password(client):
    """Ошибка валидации: пароль без цифр (422)"""
    payload = {
        "username": "bad_pass_user",
        "password": "Onlyletters",
        "email": "bad_pass@example.com",
    }
    response = client.post("/api/v1/users/create", json=payload)
    assert response.status_code == 422
    assert response.json()["success"] is False
    assert "цифр" in response.json()["error"]["message"]


def test_verify_user_by_email_success(client):
    """Успешная верификация (используя email как логин)"""
    login_data = {"login": "unique@example.com", "password": "SafePassword123"}
    response = client.post("/api/v1/users/verify", json=login_data)
    assert response.status_code == 200
    assert response.json()["data"]["username"] == "new_user"


def test_verify_user_wrong_password(client):
    """Ошибка: неверный пароль (401)"""
    login_data = {"login": "new_user", "password": "WrongPassword123"}
    response = client.post("/api/v1/users/verify", json=login_data)
    # Код 401 должен возвращаться согласно вашему API
    assert response.status_code == 401
    assert response.json()["success"] is False


def test_verify_user_not_exists(client):
    """Ошибка: пользователь не найден (404)"""
    login_data = {"login": "nobody", "password": "SomePassword1"}
    response = client.post("/api/v1/users/verify", json=login_data)
    assert response.status_code == 404
    assert response.json()["error"]["code"] == "USER_NOT_EXISTS"


def test_get_user_by_id_success(client):
    """Успешное получение существующего пользователя"""
    # Мы знаем, что пользователь 'new_user' был первым и получил ID 1
    response = client.get("/api/v1/users/1")
    assert response.status_code == 200
    assert response.json()["data"]["username"] == "new_user"


def test_get_user_by_id_not_found(client):
    """Ошибка: ID не существует (404)"""
    response = client.get("/api/v1/users/999")
    assert response.status_code == 404
    assert response.json()["success"] is False
    assert "no user with such id" in response.json()["error"]["message"].lower()


def test_get_user_by_id_invalid_type(client):
    """Ошибка валидации: ID не число (422)"""
    response = client.get("/api/v1/users/abc")
    assert response.status_code == 422
