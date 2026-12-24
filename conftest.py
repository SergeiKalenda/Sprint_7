"""Общие фикстуры и очистка тестовых данных проекта Sprint_7."""

import pytest

from api.courier_api import CourierApi
from api.order_api import OrderApi
from utils.cleanup import CleanupRegistry


@pytest.fixture
def courier_api():
    api = CourierApi()
    yield api
    api.close()


@pytest.fixture
def order_api():
    api = OrderApi()
    yield api
    api.close()


@pytest.fixture
def cleanup(courier_api, order_api):
    """Фиксирует созданные тестом данные и удаляет их после теста."""
    registry = CleanupRegistry()
    yield registry

    for track in registry.order_tracks:
        cancel_response = order_api.cancel_order(track)
        if cancel_response.status_code == 409:
            order_response = order_api.get_order_by_track(track)
            if order_response.status_code == 200:
                order_id = order_response.json().get("order", {}).get("id")
                if order_id is not None:
                    order_api.finish_order(order_id)

    for payload in registry.courier_payloads:
        login_response = courier_api.login_courier(
            {"login": payload["login"], "password": payload["password"]}
        )
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            if courier_id is not None:
                courier_api.delete_courier(courier_id)
