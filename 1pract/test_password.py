import pytest
from pydantic import ValidationError
from models import UserCreate


# Пароль слишком короткий
def test_password_too_short():
    with pytest.raises(ValidationError) as exc_info:
        UserCreate(username="testuser", password="Ab1", email="test@mail.com")
    assert "Пароль слишком короткий" in str(exc_info.value)


# Пароль слишком длинный
def test_password_too_long():
    with pytest.raises(ValidationError) as exc_info:
        UserCreate(username="testuser", password="A" * 17 + "1", email="test@mail.com")
    assert "Пароль слишком длинный" in str(exc_info.value)


# Нет заглавной буквы
def test_password_no_uppercase():
    with pytest.raises(ValidationError) as exc_info:
        UserCreate(username="testuser", password="password1", email="test@mail.com")
    assert "Пароль должен содержать хотя бы одну заглавную букву" in str(exc_info.value)


# Нет цифры
def test_password_no_digit():
    with pytest.raises(ValidationError) as exc_info:
        UserCreate(username="testuser", password="Password", email="test@mail.com")
    assert "Пароль должен содержать хотя бы одну цифру" in str(exc_info.value)


# Валидный пароль
def test_password_valid():
    user = UserCreate(username="testuser", password="Password1", email="test@mail.com")
    assert user.password == "Password1"
