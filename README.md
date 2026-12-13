# Отчёт по ОКИТ Дз №6

Исправил ошибки в [банковском клиенте](src/ru/hse/) и [тестах](tests/).
Подробно про каждую проверку и изменения в коде написал в [ANALYSIS.md](ANALYSIS.md).

При первом запуске pytest вообще не собрал тесты из-за отступа в
`AccountManager`. Когда исправил клиент и запустил на нём исходные тесты,
один всё равно упал. При первой регистрации сервер выдал сессию 0,
а в тесте стоял `assert account.active_session`. Теперь проверяю логин
и тип номера сессии. Отдельно проверил, что с нулевой сессией можно выйти.

[Вывод до исправлений](reports/before/) и [после](reports/after.md).
Локально прошли все 87 тестов, в том числе два с сервером.

## Запуск

В GitHub Actions используются Python 3.12 и Java 21. На macOS и Linux запускаю проверки из папки проекта так.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -r requirements-analysis.txt
bash scripts/check.sh
```

Отчёт появится в `static-analysis.md`. Чтобы запустить только тесты, достаточно
`python -m pytest`. Сервер из [server/](server/) поднимается автоматически.
Если он уже запущен, можно передать его адрес в `SERVER_URL`.

При `push` и `pull_request` [workflow](.github/workflows/static-analysis.yml)
запускает тот же [скрипт](scripts/check.sh). В [GitHub Actions](https://github.com/Jambuuul/okit-hw6/actions/workflows/static-analysis.yml)
можно открыть конкретный запуск и посмотреть отчёт в Summary или скачать
его в Artifacts под именем `static-analysis`.
