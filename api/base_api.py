"""Базовый API-клиент: общая отправка HTTP-запросов."""

import requests


class BaseApi:
    BASE_URL = "https://qa-scooter.education-services.ru/api/v1"
    TIMEOUT = 30

    def __init__(self):
        self.session = requests.Session()

    def close(self):
        self.session.close()

    def _request(self, method, path, **kwargs):
        return self.session.request(
            method=method,
            url=f"{self.BASE_URL}{path}",
            timeout=self.TIMEOUT,
            **kwargs,
        )
