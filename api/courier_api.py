"""Клиент ручек для работы с курьерами."""

import allure

from api.base_api import BaseApi


class CourierApi(BaseApi):
    @allure.step("POST /courier — создать курьера")
    def create_courier(self, payload):
        return self._request("POST", "/courier", json=payload)

    @allure.step("POST /courier/login — авторизовать курьера")
    def login_courier(self, payload):
        return self._request("POST", "/courier/login", json=payload)

    @allure.step("DELETE /courier/{courier_id} — удалить курьера")
    def delete_courier(self, courier_id=None):
        path = (
            f"/courier/{courier_id}"
            if courier_id is not None
            else "/courier"
        )
        return self._request("DELETE", path)
