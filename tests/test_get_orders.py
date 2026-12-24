"""Тесты ручки «Получение списка заказов»."""

import allure


@allure.epic("Яндекс.Самокат API")
@allure.feature("Список заказов")
class TestGetOrders:
    @allure.story("Получение списка заказов")
    @allure.title("GET /orders: в ответе возвращается список заказов")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_orders_returns_list(self, order_api):
        response = order_api.get_orders()
        assert response.status_code == 200
        assert isinstance(response.json().get("orders"), list)
