"""Тесты ручки «Создание заказа»."""

import allure
import pytest

from test_data import ORDER_COLOR_CASES
from utils.generators import make_order_payload


@allure.epic("Яндекс.Самокат API")
@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.story("Создание заказа с разными вариантами цвета")
    @allure.title("POST /orders: создание заказа, color={color}")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.parametrize("color", ORDER_COLOR_CASES)
    def test_create_order(self, order_api, cleanup, color):
        response = order_api.create_order(make_order_payload(color))
        body = response.json()
        track = body.get("track")
        cleanup.add_order(track)
        assert response.status_code == 201
        assert isinstance(track, int)
        assert track > 0
