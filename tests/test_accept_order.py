"""Тесты ручки «Принять заказ»."""

import allure

from utils.generators import make_courier_payload, make_order_payload


@allure.epic("Яндекс.Самокат API")
@allure.feature("Принятие заказа")
class TestAcceptOrder:
    @allure.story("Успешное принятие заказа")
    @allure.title("PUT /orders/accept: курьер принимает заказ")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_accept_order(self, courier_api, order_api, cleanup):
        courier_payload = make_courier_payload()
        courier_api.create_courier(courier_payload)
        cleanup.add_courier(courier_payload)

        login_response = courier_api.login_courier(
            {
                "login": courier_payload["login"],
                "password": courier_payload["password"],
            }
        )
        courier_id = login_response.json().get("id")

        order_response = order_api.create_order(make_order_payload())
        order_track = order_response.json().get("track")
        cleanup.add_order(order_track)

        lookup_response = order_api.get_order_by_track(order_track)
        order_id = lookup_response.json().get("order", {}).get("id")

        response = order_api.accept_order(order_id, courier_id)
        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.story("Проверка обязательных параметров")
    @allure.title("PUT /orders/accept: запрос без id курьера")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_accept_order_without_courier_id(self, order_api, cleanup):
        order_response = order_api.create_order(make_order_payload())
        order_track = order_response.json().get("track")
        cleanup.add_order(order_track)

        lookup_response = order_api.get_order_by_track(order_track)
        order_id = lookup_response.json().get("order", {}).get("id")

        response = order_api.accept_order(order_id)
        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": "Недостаточно данных для поиска",
        }

    @allure.story("Несуществующий курьер")
    @allure.title("PUT /orders/accept: запрос с неверным id курьера")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_accept_order_with_wrong_courier_id(self, order_api, cleanup):
        order_response = order_api.create_order(make_order_payload())
        order_track = order_response.json().get("track")
        cleanup.add_order(order_track)

        lookup_response = order_api.get_order_by_track(order_track)
        order_id = lookup_response.json().get("order", {}).get("id")

        response = order_api.accept_order(order_id, courier_id=999999999)
        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": "Курьера с таким id не существует",
        }

    @allure.story("Проверка обязательных параметров")
    @allure.title("PUT /orders/accept: запрос без id заказа")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_accept_order_without_order_id(
        self, courier_api, order_api, cleanup
    ):
        payload = make_courier_payload()
        courier_api.create_courier(payload)
        cleanup.add_courier(payload)

        login_response = courier_api.login_courier(
            {"login": payload["login"], "password": payload["password"]}
        )
        courier_id = login_response.json().get("id")

        response = order_api.accept_order(
            order_id=None, courier_id=courier_id
        )
        assert response.status_code == 404
        assert response.json() == {"code": 404, "message": "Not Found."}

    @allure.story("Несуществующий заказ")
    @allure.title("PUT /orders/accept: запрос с неверным id заказа")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_accept_order_with_wrong_order_id(
        self, courier_api, order_api, cleanup
    ):
        payload = make_courier_payload()
        courier_api.create_courier(payload)
        cleanup.add_courier(payload)

        login_response = courier_api.login_courier(
            {"login": payload["login"], "password": payload["password"]}
        )
        courier_id = login_response.json().get("id")

        response = order_api.accept_order(
            order_id=999999999, courier_id=courier_id
        )
        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": "Заказа с таким id не существует",
        }
