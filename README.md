# Makefile Practice Project

Этот репозиторий демонстрирует автоматизацию типичных действий Python-проекта через `Makefile`:

- создание локального виртуального окружения;
- установку зависимостей;
- запуск приложения;
- проверку соответствия импортов и `requirements.txt`;
- проверку типов;
- проверку стиля;
- запуск тестов;
- объединение всех проверок в единую цепочку.

## Структура

- `Makefile` — единая точка входа.
- `requirements.txt` — runtime-зависимости.
- `requirements-dev.txt` — инструменты разработки и проверки.
- `scripts/check_requirements.py` — проверка импортов против `requirements.txt`.
- `src/` — исходный код.
- `tests/` — тесты.

## Последовательность действий без Make

1. Создать виртуальное окружение: `python3 -m venv .venv`.
2. Установить зависимости:
   `./.venv/bin/pip install -r requirements-dev.txt`.
3. Запустить приложение:
   `./.venv/bin/python src/app.py`.
4. Проверить зависимости:
   `./.venv/bin/python scripts/check_requirements.py --source-dir src --requirements requirements.txt`.
5. Проверить типы:
   `./.venv/bin/mypy src`.
6. Проверить стиль:
   `./.venv/bin/ruff check src tests scripts`.
7. Запустить тесты:
   `PYTHONPATH=src ./.venv/bin/pytest -q`.

## Работа через Make

- `make venv` — создать `.venv`.
- `make install` — установить зависимости в `.venv`.
- `make run` — запустить приложение.
- `make check-requirements` — проверка импортов и зависимостей.
- `make typecheck` — статическая проверка типов.
- `make lint` — проверка стиля.
- `make format` — автоформатирование.
- `make format-check` — проверка форматирования без изменений.
- `make test` — запуск тестов.
- `make check` — полный набор проверок (`check-requirements`, `typecheck`, `lint`, `test`).
- `make clean` — удалить окружение и кэши.

## Почему здесь нет `source .venv/bin/activate`

`make` выполняет каждую строку target в отдельном shell, поэтому ручная активация окружения не сохраняется между командами. По этой причине в `Makefile` используются явные пути вида `.venv/bin/python`, `.venv/bin/pip`, `.venv/bin/ruff` и т.д.
