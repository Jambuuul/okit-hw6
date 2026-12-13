from secrets import token_hex

import pytest
from unittest import mock

from ru.hse.OperationException import OperationException
from ru.hse.Account import Account
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.Client import Client
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.IAccountDataSource import IAccountDataSource


class TestServerlessClientIntegrationAuth:
    def setup_method(self):
        self.data_source = mock.create_autospec(
            IAccountDataSource, instance=True, spec_set=True
        )
        self.auth_source = mock.create_autospec(
            IAuthorizationSource, instance=True, spec_set=True
        )

    def test_client_login_correct_success(self):
        correct_login = "someLogin"
        correct_password = token_hex(8)
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )

        client = Client(self.auth_source, self.data_source)

        account = client.login(correct_login, correct_password)

        assert account is not None, "Account is null after succeed login"
        assert (
            account.active_session == session_id
        ), "Active session incorrect after correct login"

    @pytest.mark.parametrize(
        "exception_code, body",
        [
            (OperationResponse.CONNECTION_ERROR, None),
            (OperationResponse.NO_USER_INCORRECT_PASSWORD, None),
            (OperationResponse.ALREADY_LOGGED, 1),
        ],
    )
    def test_client_login_exceptions(self, exception_code, body):
        correct_login = "someLogin"
        correct_password = token_hex(8)

        self.auth_source.login.return_value = OperationResponse(exception_code, body)

        client = Client(self.auth_source, self.data_source)

        with pytest.raises(OperationException) as excinfo:
            client.login(correct_login, correct_password)

        assert excinfo.value.response.body == body
        assert (
            excinfo.value.response.code == exception_code
        ), "Exception code is not relevant to server answer"

    def test_client_logout_login_correct_success(self):
        correct_login = "someLogin"
        correct_password = token_hex(8)
        session_id = 1

        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id + 1),
        ]
        self.auth_source.logout.return_value = OperationResponse(
            OperationResponse.SUCCEED
        )

        client = Client(self.auth_source, self.data_source)
        account = client.login(correct_login, correct_password)
        client.logout(account)

        account = client.login(correct_login, correct_password)

        assert (
            account is not None
        ), "Login - logout - login sequence needs to be succeed but it is not"

        assert account.active_session == session_id + 1

    def test_client_login_login_already_logged(self):
        correct_login = "someLogin"
        correct_password = token_hex(8)
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )

        client = Client(self.auth_source, self.data_source)
        client.login(correct_login, correct_password)

        with pytest.raises(OperationException) as excinfo:
            client.login(correct_login, correct_password)

        exc = excinfo.value
        self.auth_source.login.assert_called_once_with(
            correct_login, f"encoded_{correct_password}"
        )
        assert exc.response.code == OperationResponse.ALREADY_LOGGED
        assert exc.response.body == session_id

    def test_client_logout_not_logged_remote(self):
        correct_login = "someLogin"
        correct_password = token_hex(8)
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )
        self.auth_source.logout.return_value = OperationResponse(
            OperationResponse.NOT_LOGGED, None
        )

        client = Client(self.auth_source, self.data_source)
        account = client.login(correct_login, correct_password)

        with pytest.raises(OperationException) as excinfo:
            client.logout(account)

        exc = excinfo.value

        assert (
            exc is not None
        ), "server returned not logged logout is not resulted by non-empty exeption"
        assert (
            exc.response is not None
        ), "server returned not logged logout causes null response"
        assert (
            exc.response.code == OperationResponse.NOT_LOGGED
        ), "server returned not logged logout causes non NOT LOGGER return code"

    def test_client_logout_not_logged_local(self):
        correct_login = "someLogin"

        session_id = 1
        client = Client(self.auth_source, self.data_source)
        account = Account(correct_login)
        account.active_session = session_id
        account.init_data_storage(self.data_source)

        with pytest.raises(OperationException) as exc_info:
            client.logout(account)

        exc = exc_info.value
        assert (
            exc is not None
        ), "not logged logout is not resulted by non-empty exeption"
        assert exc.response is not None, "not logged logout causes null response"
        assert exc.response.code == OperationResponse.NOT_LOGGED
        self.auth_source.logout.assert_not_called()

    def test_client_logout_logged_success(self):
        correct_login = "someLogin"
        correct_password = token_hex(8)
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )
        self.auth_source.logout.return_value = OperationResponse(
            OperationResponse.SUCCEED, None
        )

        client = Client(self.auth_source, self.data_source)
        account = client.login(correct_login, correct_password)

        result = client.logout(account)

        assert result is True, "Logout not succeed but it tends to be so"

    @pytest.mark.parametrize(
        "exception_code",
        [
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ],
    )
    def test_client_logout_exceptions(self, exception_code):
        correct_login = "someLogin"
        correct_password = token_hex(8)
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )
        self.auth_source.logout.return_value = OperationResponse(exception_code, None)

        client = Client(self.auth_source, self.data_source)
        account = client.login(correct_login, correct_password)

        with pytest.raises(OperationException) as exc_info:
            client.logout(account)

        exc = exc_info.value
        assert (
            exc.response is not None
        ), "Exception responce object is null after incorrect login"
        assert (
            exc.response.code == exception_code
        ), "Exception code is not relevant to server answer"

    def test_client_double_logout_logged_success(self):
        correct_login = "someLogin"
        correct_password = token_hex(8)
        session_id = 1

        self.auth_source.login.return_value = OperationResponse(
            OperationResponse.SUCCEED, session_id
        )
        self.auth_source.logout.return_value = OperationResponse(
            OperationResponse.SUCCEED
        )

        client = Client(self.auth_source, self.data_source)
        account = client.login(correct_login, correct_password)
        client.logout(account)

        with pytest.raises(OperationException) as exc_info:
            client.logout(account)

        exc = exc_info.value

        assert (
            exc is not None
        ), "second attempt logout is not resulted by non-empty exeption"
        assert exc.response is not None, "second attempt logout causes null response"
        assert exc.response.code == OperationResponse.NOT_LOGGED
        self.auth_source.logout.assert_called_once_with(correct_login, session_id)
