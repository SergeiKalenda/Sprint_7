"""Тесты ручки «Получить заказ по его номеру»."""

import allure

from utils.generators import make_order_payload


@allure.epic("Яндекс.Самокат API")
@allure.feature("Получение заказа по номеру")
class TestGetOrderByTrack:
    @allure.story("Успешное получение заказа")
    @allure.title("GET /orders/track: получение существующего заказа")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_get_order_by_track(self, order_api, cleanup):
        create_response = order_api.create_order(make_order_payload())
        track = create_response.json().get("track")
        cleanup.add_order(track)

        response = order_api.get_order_by_track(track)
        order = response.json().get("order")
        assert response.status_code == 200
        assert isinstance(order, dict)
        assert order.get("track") == track

    @allure.story("Проверка обязательных параметров")
    @allure.title("GET /orders/track: запрос без номера заказа")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_order_by_track_without_track(self, order_api):
        response = order_api.get_order_by_track()
        assert response.status_code == 400
        assert response.json() == {
            "code": 400,
            "message": "Недостаточно данных для поиска",
        }

    @allure.story("Несуществующий заказ")
    @allure.title("GET /orders/track: запрос с несуществующим заказом")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_nonexistent_order_by_track(self, order_api):
        response = order_api.get_order_by_track(999999999)
        assert response.status_code == 404
        assert response.json() == {
            "code": 404,
            "message": "Заказ не найден",
        }
