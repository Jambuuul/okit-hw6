import os
import shutil
import socket
import time
from pathlib import Path
from secrets import token_hex
from subprocess import PIPE, Popen, TimeoutExpired  # nosec B404

import pytest

from ru.hse.client.Client import Client


@pytest.fixture(scope="module")
def server_url(tmp_path_factory):
    external = os.getenv("SERVER_URL")
    if external:
        yield external
        return

    java_home = os.getenv("JAVA_HOME")
    java = str(Path(java_home) / "bin" / "java") if java_home else shutil.which("java")
    if not java:
        pytest.fail("Java not found")

    jar = Path(__file__).resolve().parents[4] / "server" / "HomeTask04Java.jar"
    work_dir = tmp_path_factory.mktemp("server")
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]

    log = work_dir / "server.log"
    ready = f"Server is running on http://localhost:{port}"
    with log.open("wb") as output:
        server = Popen(  # nosec B603
            [java, "-jar", str(jar), str(port)], cwd=work_dir, stdin=PIPE, stdout=output
        )
    with server as process:
        try:
            deadline = time.monotonic() + 12
            while time.monotonic() < deadline:
                if process.poll() is not None:
                    pytest.fail(f"Server exited with code {process.returncode}")
                if ready in log.read_text(encoding="utf-8", errors="replace"):
                    break
                time.sleep(0.1)
            else:
                pytest.fail("Server did not start in 12 seconds")
            yield f"http://127.0.0.1:{port}"
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except TimeoutExpired:
                process.kill()


@pytest.fixture
def client(server_url):
    client = Client(server_url, None)
    yield client
    accounts = client.get_account_manager().active_accounts
    for account in list(accounts.values()):
        client.logout(account)


@pytest.fixture
def credentials(client):
    login = "login_" + token_hex(8)
    password = token_hex(12)
    account = client.register(login, password)
    client.logout(account)
    return login, password


class TestServerClientSystem:
    def test_client_register_success(self, client):
        login = "register_" + token_hex(8)
        password = token_hex(12)

        account = client.register(login, password)

        assert account is not None
        assert account.login == login
        assert type(account.active_session) is int

    def test_client_login_success(self, client, credentials):
        login, password = credentials

        account = client.login(login, password)

        assert account is not None
        assert account.login == login
        assert type(account.active_session) is int
