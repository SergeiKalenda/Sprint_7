"""Параметризованные тестовые данные для ручек API."""

import pytest


MISSING_COURIER_FIELDS = [
    pytest.param("login", id="without-login"),
    pytest.param("password", id="without-password"),
]

MISSING_LOGIN_FIELDS = [
    pytest.param("login", id="without-login"),
    pytest.param("password", id="without-password"),
]

ORDER_COLOR_CASES = [
    pytest.param(["BLACK"], id="BLACK"),
    pytest.param(["GREY"], id="GREY"),
    pytest.param(["BLACK", "GREY"], id="BLACK-and-GREY"),
    pytest.param(None, id="without-color"),
]
