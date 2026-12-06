# DevOps documentation site

Учебный проект для проверки Python-кода с помощью Pylint и публикации
документации MkDocs через GitHub Actions и GitHub Pages.

## Локальный запуск

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
pylint --fail-under=8.0 app.py
mkdocs build --strict
mkdocs serve
```

Сайт будет доступен по адресу `http://127.0.0.1:8000`.

## Структура

- `app.py` — небольшой модуль для проверки Pylint.
- `docs/` — страницы документации.
- `.github/workflows/` — проверки Pylint и сборка/публикация Pages.
- `mkdocs.yml` — конфигурация MkDocs.

GitHub Pages публикует только результат успешной строгой сборки MkDocs.
Подробности о проверках и порядке публикации приведены в документации.
