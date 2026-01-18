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
