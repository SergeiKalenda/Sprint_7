"""Тесты ручки «Логин курьера»."""

import allure
import pytest

from test_data import MISSING_LOGIN_FIELDS
from utils.generators import generate_random_string, make_courier_payload


@allure.epic("Яндекс.Самокат API")
@allure.feature("Логин курьера")
class TestLoginCourier:
    @allure.story("Успешная авторизация")
    @allure.title("POST /courier/login: успешная авторизация курьера")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_login_courier(self, courier_api, cleanup):
        payload = make_courier_payload()
        courier_api.create_courier(payload)
        cleanup.add_courier(payload)

        response = courier_api.login_courier(
            {"login": payload["login"], "password": payload["password"]}
        )
        body = response.json()
        assert response.status_code == 200
        assert set(body) == {"id"}
        assert isinstance(body["id"], int)
        assert body["id"] > 0

    @allure.story("Неверные учётные данные")
    @allure.title("POST /courier/login: неверный пароль")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_with_wrong_password(self, courier_api, cleanup):
        payload = make_courier_payload()
        courier_api.create_courier(payload)
        cleanup.add_courier(payload)

        response = courier_api.login_courier(
            {
                "login": payload["login"],
                "password": f"{payload['password']}_wrong",
            }
        )
        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": "Учетная запись не найдена",
        }

    @allure.story("Неверные учётные данные")
    @allure.title("POST /courier/login: неверный логин")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_with_wrong_login(self, courier_api, cleanup):
        payload = make_courier_payload()
        courier_api.create_courier(payload)
        cleanup.add_courier(payload)

        response = courier_api.login_courier(
            {
                "login": f"wrong_{payload['login']}",
                "password": payload["password"],
            }
        )
        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": "Учетная запись не найдена",
        }

    @allure.story("Неверные учётные данные")
    @allure.title("POST /courier/login: несуществующий пользователь")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_with_nonexistent_user(self, courier_api):
        response = courier_api.login_courier(
            {
                "login": f"unknown_{generate_random_string(10)}",
                "password": generate_random_string(10),
            }
        )
        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": "Учетная запись не найдена",
        }

    @allure.story("Проверка обязательных полей")
    @allure.title("POST /courier/login: авторизация без поля {missing_field}")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("missing_field", MISSING_LOGIN_FIELDS)
    def test_login_without_required_field(self, courier_api, missing_field):
        courier = make_courier_payload()
        payload = {
            "login": courier["login"],
            "password": courier["password"],
        }
        payload.pop(missing_field)
        response = courier_api.login_courier(payload)
        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": "Недостаточно данных для входа",
        }
