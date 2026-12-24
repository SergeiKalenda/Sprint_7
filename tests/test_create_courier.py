"""Тесты ручки «Создание курьера»."""

import allure
import pytest

from test_data import MISSING_COURIER_FIELDS
from utils.generators import make_courier_payload


@allure.epic("Яндекс.Самокат API")
@allure.feature("Создание курьера")
class TestCreateCourier:
    @allure.story("Успешное создание курьера")
    @allure.title("POST /courier: создание нового курьера")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_courier(self, courier_api, cleanup):
        payload = make_courier_payload()
        response = courier_api.create_courier(payload)
        cleanup.add_courier(payload)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.story("Проверка уникальности логина")
    @allure.title("POST /courier: повторное создание курьера с тем же логином")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_duplicate_courier(self, courier_api, cleanup):
        payload = make_courier_payload()
        courier_api.create_courier(payload)
        cleanup.add_courier(payload)

        response = courier_api.create_courier(payload)
        assert response.status_code == 409
        assert response.json() == {
            "code": 409,
            "message": "Этот логин уже используется. Попробуйте другой.",
        }

    @allure.story("Проверка обязательных полей")
    @allure.title("POST /courier: создание курьера без поля {missing_field}")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("missing_field", MISSING_COURIER_FIELDS)
    def test_create_courier_without_required_field(
        self, courier_api, missing_field
    ):
        payload = make_courier_payload()
        payload.pop(missing_field)
        response = courier_api.create_courier(payload)
        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": "Недостаточно данных для создания учетной записи",
        }
