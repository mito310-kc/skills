"""Login. The wait below is shorter than the client limit."""

import time

LOGIN_WAIT_SECONDS = 6


def login(user: str, password: str) -> bool:
    time.sleep(LOGIN_WAIT_SECONDS)
    return user == "admin" and password == "secret"
