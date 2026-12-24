"""Генерация уникальных курьеров и тестовых заказов."""

import random
import string
from datetime import date, timedelta
from uuid import uuid4


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return "".join(random.choice(letters) for _ in range(length))


def make_courier_payload():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10),
    }


def make_order_payload(color=None):
    payload = {
        "firstName": "Тест",
        "lastName": "Спринт7",
        "address": "Москва, улица Тверская, 1",
        "metroStation": "4",
        "phone": "+7 900 555 35 35",
        "rentTime": 3,
        "deliveryDate": (date.today() + timedelta(days=5)).isoformat(),
        "comment": f"Sprint 7 API test {uuid4().hex[:8]}",
    }
    if color is not None:
        payload["color"] = color
    return payload
