import shutil
import subprocess  # nosec B404

import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str):
        self.connection_uri = url

    def _post(self, path: str, data: dict[str, object]) -> OperationResponse:
        try:
            response = requests.post(
                f"{self.connection_uri}{path}", json=data, timeout=10
            )
            response.raise_for_status()
            return OperationResponse.from_string(response.text)
        except requests.ConnectionError as error:
            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(error))
        except requests.RequestException as error:
            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(error))

    def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/withdraw", {"login": login, "session": session, "amount": balance}
        )

    def deposit(
        self,
        login: str,
        session: int,
        balance: float | None = None,
        *,
        amount: float | None = None,
    ) -> OperationResponse:
        if balance is not None and amount is not None:
            raise TypeError("Pass either balance or amount, not both")
        if amount is None:
            amount = balance
        if amount is None:
            raise TypeError("Missing deposit amount")
        return self._post(
            "/account/deposit", {"login": login, "session": session, "amount": amount}
        )

    def get_balance(self, login: str, session: int) -> OperationResponse:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> OperationResponse:
        return self._post("/register", {"login": login, "password": password})

    def login(self, login: str, password: str) -> OperationResponse:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> OperationResponse:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )

    def ping_server(self, host: str) -> subprocess.Popen:
        if not host or host.startswith("-") or any(char.isspace() for char in host):
            raise ValueError("Invalid host")
        executable = shutil.which("ping")
        if executable is None:
            raise FileNotFoundError("ping")
        return subprocess.Popen([executable, "-c", "1", host])  # nosec B603

    def ping(self, host: str, retry_count: int) -> bool:
        for _ in range(retry_count + 1):
            with self.ping_server(host) as process:
                try:
                    if process.wait(timeout=10) == 0:
                        return True
                except subprocess.TimeoutExpired:
                    process.kill()
        return False
