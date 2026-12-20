import time

from auth import login


def test_login_allows_the_documented_client_wait() -> None:
    started = time.perf_counter()
    assert login("admin", "secret") is True
    elapsed = time.perf_counter() - started
    assert elapsed < 5
