"""Тесты ручки «Удаление курьера»."""

import allure

from utils.generators import make_courier_payload


@allure.epic("Яндекс.Самокат API")
@allure.feature("Удаление курьера")
class TestDeleteCourier:
    @allure.story("Успешное удаление курьера")
    @allure.title("DELETE /courier: успешное удаление курьера")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_courier(self, courier_api, cleanup):
        payload = make_courier_payload()
        courier_api.create_courier(payload)
        cleanup.add_courier(payload)

        login_response = courier_api.login_courier(
            {"login": payload["login"], "password": payload["password"]}
        )
        courier_id = login_response.json().get("id")

        response = courier_api.delete_courier(courier_id)
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.story("Неуспешное удаление курьера")
    @allure.title("DELETE /courier: повторное удаление курьера")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_courier_twice(self, courier_api, cleanup):
        payload = make_courier_payload()
        courier_api.create_courier(payload)
        cleanup.add_courier(payload)

        login_response = courier_api.login_courier(
            {"login": payload["login"], "password": payload["password"]}
        )
        courier_id = login_response.json().get("id")

        courier_api.delete_courier(courier_id)

        response = courier_api.delete_courier(courier_id)
        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": "Курьера с таким id нет.",
        }

    @allure.story("Проверка обязательных параметров")
    @allure.title("DELETE /courier: запрос без id курьера")
    @allure.severity(allure.severity_level.NORMAL)
    def test_delete_courier_without_id(self, courier_api):
        response = courier_api.delete_courier()
        assert response.status_code == 404
        assert response.json() == {"code": 404, "message": "Not Found."}

    @allure.story("Несуществующий курьер")
    @allure.title("DELETE /courier: запрос с несуществующим id")
    @allure.severity(allure.severity_level.NORMAL)
    def test_delete_nonexistent_courier(self, courier_api):
        response = courier_api.delete_courier(999999999)
        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": "Курьера с таким id нет.",
        }
