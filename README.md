# Отчёт по ОКИТ Дз №6

Исправил ошибки в [банковском клиенте](src/ru/hse/) и [тестах](tests/).
В [ANALYSIS.md](ANALYSIS.md) разобрал замечания анализаторов и привёл
результаты до и после исправлений.

Pyrefly нашёл расхождение в названии аргумента у `deposit`.
У `withdraw` я по своей инициативе тоже заменил `balance` на `amount`
в [интерфейсе](src/ru/hse/IAccountDataSource.py) и [реализации](src/ru/hse/client/ApiClient.py).
В задании этого не требовали. При снятии мы передаём сумму операции,
а остаток на счёте получаем в ответе. В п. 3.4 привёл пример с сервером
из задания. Изменения в обработке сессий разобрал в п. 3.1 и 3.3.

В исходниках из-за отступа в `AccountManager` pytest не мог собрать тесты.
Ещё одна ошибка была в тесте регистрации. Сервер выдаёт первой сессии
номер 0, а проверка `assert account.active_session` на нём падает.
Теперь проверяю логин и тип номера сессии. Отдельно проверил, что с нулевой
сессией можно выйти.

[Вывод до исправлений](reports/before/) и [после](reports/after.md).
Прошли все 89 тестов, в том числе два с сервером.

## Запуск

В GitHub Actions используются Python 3.12 и Java 21. На macOS и Linux
запускаю проверки из папки проекта так.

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
