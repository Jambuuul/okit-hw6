# Результаты проверок

Python 3.12.13, Darwin

## 1. Black

```text
$ black --check --diff src tests vulture_whitelist.py
All done! ✨ 🍰 ✨
18 files would be left unchanged.

```

Код возврата: 0

## 2. Flake8

```text
$ flake8 src --extend-ignore=CCR001

```

Код возврата: 0

## 3. Когнитивная сложность

```text
$ flake8 src --select=CCR001 --max-cognitive-complexity=7

```

Код возврата: 0

## 4. Pyrefly

```text
$ pyrefly check
 INFO Checking project configured at `./pyrefly.toml`
 INFO 0 errors

```

Код возврата: 0

## 5.1. Vulture, src

```text
$ vulture src vulture_whitelist.py

```

Код возврата: 0

## 5.2. Vulture, tests

```text
$ vulture tests vulture_whitelist.py

```

Код возврата: 0

## 6.1. Bandit, src

```text
$ bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.13
Run started:2026-12-13 19:33:29.605376+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 531
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

```

Код возврата: 0

## 6.2. Bandit, tests

```text
$ bandit -r tests -c bandit-tests.yaml
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	using config: bandit-tests.yaml
[main]	INFO	running on Python 3.12.13
Run started:2026-12-13 19:33:29.761106+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 1334
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 2

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

```

Код возврата: 0

## 7. Pytest

```text
$ python -m pytest -v
============================= test session starts ==============================
platform darwin -- Python 3.12.13, pytest-8.1.1, pluggy-1.7.0 -- .venv/bin/python
cachedir: .pytest_cache
rootdir: .
configfile: pytest.ini
testpaths: tests
plugins: platformdirs-4.14.10
collecting ... collected 90 items

tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success PASSED [  1%]
tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success PASSED [  2%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_success PASSED [  3%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_invalid_credentials PASSED [  4%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_remote PASSED [  5%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_local PASSED [  6%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_success PASSED [  7%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_remote PASSED [  8%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_local PASSED [ 10%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_first PASSED [ 11%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_second PASSED [ 12%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_account_manager_init_null_argument_both PASSED [ 13%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_null_argument_first PASSED [ 14%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_null_argument_second PASSED [ 15%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_null_account PASSED [ 16%]
tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_incorrect_session PASSED [ 17%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_no_source PASSED [ 18%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_success PASSED [ 20%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[2] PASSED [ 21%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[11] PASSED [ 22%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[5] PASSED [ 23%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_source PASSED [ 24%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_money PASSED [ 25%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_success PASSED [ 26%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[2] PASSED [ 27%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[11] PASSED [ 28%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[5] PASSED [ 30%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_no_source PASSED [ 31%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_success PASSED [ 32%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[2] PASSED [ 33%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[11] PASSED [ 34%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[5] PASSED [ 35%]
tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_account_get_login PASSED [ 36%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_correct_success PASSED [ 37%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[11-None] PASSED [ 38%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[3-None] PASSED [ 40%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_exceptions[1-1] PASSED [ 41%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_login_correct_success PASSED [ 42%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_login_already_logged PASSED [ 43%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_remote PASSED [ 44%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_local PASSED [ 45%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_logged_success PASSED [ 46%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[11] PASSED [ 47%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[5] PASSED [ 48%]
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_double_logout_logged_success PASSED [ 50%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_correct_success PASSED [ 51%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_local_not_logged_exceptions PASSED [ 52%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[2] PASSED [ 53%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[11] PASSED [ 54%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[5] PASSED [ 55%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_success PASSED [ 56%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_get_balance_test_success PASSED [ 57%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_local_not_logged_exception PASSED [ 58%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_not_logged_exception_get_balance PASSED [ 60%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[2] PASSED [ 61%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[11] PASSED [ 62%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[5] PASSED [ 63%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[2] PASSED [ 64%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[11] PASSED [ 65%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[5] PASSED [ 66%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_no_money PASSED [ 67%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_successful PASSED [ 68%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_correct_balance_success PASSED [ 70%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_exception PASSED [ 71%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_get_balance PASSED [ 72%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[2] PASSED [ 73%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[11] PASSED [ 74%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[5] PASSED [ 75%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[2] PASSED [ 76%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[11] PASSED [ 77%]
tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[5] PASSED [ 78%]
tests/test_regressions.py::test_register_accepts_zero_session PASSED     [ 80%]
tests/test_regressions.py::test_logout_sends_zero_session PASSED         [ 81%]
tests/test_regressions.py::test_remote_duplicate_registration PASSED     [ 82%]
tests/test_regressions.py::test_bad_login_session[None] PASSED           [ 83%]
tests/test_regressions.py::test_bad_login_session[1] PASSED              [ 84%]
tests/test_regressions.py::test_bad_login_session[True] PASSED           [ 85%]
tests/test_regressions.py::test_logout_with_wrong_session_keeps_active_account PASSED [ 86%]
tests/test_regressions.py::test_login_errors_are_independent PASSED      [ 87%]
tests/test_regressions.py::test_deposit_incorrect_session PASSED         [ 88%]
tests/test_regressions.py::test_nested_message_with_separator PASSED     [ 90%]
tests/test_regressions.py::test_string_with_body PASSED                  [ 91%]
tests/test_regressions.py::test_malformed_response[wrong] PASSED         [ 92%]
tests/test_regressions.py::test_malformed_response[0|1] PASSED           [ 93%]
tests/test_regressions.py::test_malformed_response[1|9|unknown] PASSED   [ 94%]
tests/test_regressions.py::test_malformed_response[0|2|!] PASSED         [ 95%]
tests/test_regressions.py::test_deposit_sends_amount[amount] PASSED      [ 96%]
tests/test_regressions.py::test_deposit_sends_amount[balance] PASSED     [ 97%]
tests/test_regressions.py::test_withdraw_returns_server_response PASSED  [ 98%]
tests/test_regressions.py::test_ping_retries_after_failure PASSED        [100%]

============================== 90 passed in 1.28s ==============================

```

Код возврата: 0

