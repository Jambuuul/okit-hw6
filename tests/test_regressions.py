from secrets import token_hex
from unittest.mock import create_autospec, patch

import pytest

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client


@pytest.fixture
def auth():
    return create_autospec(IAuthorizationSource, instance=True, spec_set=True)


@pytest.fixture
def data():
    return create_autospec(IAccountDataSource, instance=True, spec_set=True)


def test_register_accepts_zero_session(auth, data):
    auth.register.return_value = OperationResponse(OperationResponse.SUCCEED, 0)
    manager = AccountManager(auth, data)
    password = token_hex(8)

    account = manager.register("alice", password)

    assert account.active_session == 0
    assert account.storage is data
    auth.register.assert_called_once_with("alice", f"encoded_{password}")


def test_logout_sends_zero_session(auth, data):
    auth.login.return_value = OperationResponse(OperationResponse.SUCCEED, 0)
    auth.logout.return_value = OperationResponse(OperationResponse.SUCCEED)
    manager = AccountManager(auth, data)
    account = manager.login("alice", token_hex(8))

    result = manager.logout(account)

    assert result is True
    auth.logout.assert_called_once_with("alice", 0)
    assert "alice" not in manager.active_accounts


def test_remote_duplicate_registration(auth, data):
    auth.register.return_value = OperationResponse(OperationResponse.ALREADY_INITIATED)
    client = Client(auth, data)

    with pytest.raises(OperationException) as failure:
        client.register("alice", token_hex(8))

    assert failure.value.response.code == OperationResponse.ALREADY_INITIATED
    assert not client.get_account_manager().active_accounts


@pytest.mark.parametrize("body", [None, "1", True])
def test_bad_login_session(auth, data, body):
    response = OperationResponse(OperationResponse.SUCCEED, body)
    auth.login.return_value = response
    manager = AccountManager(auth, data)

    account = manager.login("alice", token_hex(8))

    (error,) = manager.get_exceptions()
    assert account is None
    assert error.response.code == OperationResponse.INCORRECT_RESPONSE
    assert error.response.body is response


def test_logout_with_wrong_session_keeps_active_account(auth, data):
    auth.login.return_value = OperationResponse(OperationResponse.SUCCEED, 12)
    manager = AccountManager(auth, data)
    active = manager.login("alice", token_hex(8))
    old = Account("alice")
    old.active_session = 11

    result = manager.logout(old)

    assert result is False
    assert manager.active_accounts["alice"] is active
    assert (
        manager.get_exceptions()[0].response.code == OperationResponse.INCORRECT_SESSION
    )
    auth.logout.assert_not_called()


def test_login_errors_are_independent(auth, data):
    first = AccountManager(auth, data)
    second = AccountManager(auth, data)
    first.login("", token_hex(8))
    (previous,) = first.get_exceptions()

    second.login("", token_hex(8))

    (current,) = second.get_exceptions()
    assert current.response.code == OperationResponse.NULL_ARGUMENT
    assert current.response is not previous.response
    auth.login.assert_not_called()


def test_deposit_incorrect_session(data):
    data.deposit.return_value = OperationResponse(OperationResponse.INCORRECT_SESSION)
    account = Account("alice")
    account.init_data_storage(data)
    account.active_session = 3

    result = account.deposit(10.0)

    assert result.code == OperationResponse.INCORRECT_SESSION
    data.deposit.assert_called_once_with("alice", 3, 10.0)


def test_nested_message_with_separator():
    response = OperationResponse.from_string("4|3|5|1|left|right")

    assert response.code == OperationResponse.INCORRECT_RESPONSE
    assert response.body.code == OperationResponse.UNDEFINED_ERROR
    assert response.body.body == "left|right"


def test_string_with_body():
    response = OperationResponse(OperationResponse.SUCCEED, 12.5)

    text = str(response)

    assert text == "SUCCEED[12.5]"


@pytest.mark.parametrize("message", ["wrong", "0|1", "1|9|unknown", "0|2|!"])
def test_malformed_response(message):
    response = OperationResponse.from_string(message)

    assert response.code == OperationResponse.UNDEFINED_ERROR
    assert response.body == message


@patch("ru.hse.client.ApiClient.requests.post", autospec=True)
@pytest.mark.parametrize("parameter", ["amount", "balance"])
def test_deposit_sends_amount(post, parameter):
    post.return_value.text = "2"
    api = ApiClient("http://localhost:7000")

    result = api.deposit("alice", 0, **{parameter: 25.0})

    assert result.code == OperationResponse.NOT_LOGGED
    post.assert_called_once_with(
        "http://localhost:7000/account/deposit",
        json={"login": "alice", "session": 0, "amount": 25.0},
        timeout=10,
    )


@patch("ru.hse.client.ApiClient.requests.post", autospec=True)
def test_withdraw_returns_server_response(post):
    post.return_value.text = "2"
    api = ApiClient("http://localhost:7000")

    result = api.withdraw("alice", 0, 25.0)

    assert result.code == OperationResponse.NOT_LOGGED
    post.assert_called_once_with(
        "http://localhost:7000/account/withdraw",
        json={"login": "alice", "session": 0, "amount": 25.0},
        timeout=10,
    )
    post.return_value.raise_for_status.assert_called_once_with()


@patch.object(ApiClient, "ping_server", autospec=True)
def test_ping_retries_after_failure(start):
    start.return_value.__enter__.return_value.wait.side_effect = [1, 0]
    api = ApiClient("http://localhost:7000")

    result = api.ping("localhost", retry_count=1)

    assert result is True
    assert start.call_count == 2
