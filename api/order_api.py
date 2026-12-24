"""Клиент ручек для работы с заказами."""

import allure

from api.base_api import BaseApi


class OrderApi(BaseApi):
    @allure.step("POST /orders — создать заказ")
    def create_order(self, payload):
        return self._request("POST", "/orders", json=payload)

    @allure.step("GET /orders — получить список заказов")
    def get_orders(self, params=None):
        return self._request("GET", "/orders", params=params)

    @allure.step("PUT /orders/accept — принять заказ")
    def accept_order(self, order_id=None, courier_id=None):
        path = (
            f"/orders/accept/{order_id}"
            if order_id is not None
            else "/orders/accept"
        )
        params = (
            {"courierId": courier_id}
            if courier_id is not None
            else None
        )
        return self._request("PUT", path, params=params)

    @allure.step("GET /orders/track — получить заказ по номеру")
    def get_order_by_track(self, track=None):
        params = {"t": track} if track is not None else None
        return self._request("GET", "/orders/track", params=params)

    @allure.step("PUT /orders/cancel — отменить заказ")
    def cancel_order(self, track):
        return self._request(
            "PUT", "/orders/cancel", params={"track": track}
        )

    @allure.step("PUT /orders/finish/{order_id} — завершить заказ")
    def finish_order(self, order_id):
        return self._request("PUT", f"/orders/finish/{order_id}")
