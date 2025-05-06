# Pomogi_lichno_backend

##  Технологии
* Django 5.2
* Python 3.12
* DRF (Django REST Framework)

## Сборка и запуск (На Mac, Linux)

```
 git clone https://github.com/OksShubina/Pomogi_lichno_backend.git
 git checkout develop
 cd Pomogi_lichno_backend
 python3.12 -m venv .venv
 source .venv/bin/activate
 pip install -r requirements.txt 
 pre-commit install
 cd help_personally
 cp .env.example .env
 python manage.py makemigrations
 python manage.py runserver
```
* Если при коммите линтер Ruff выдал ошибки, то вероятнее всего он их исправит(в `.pre-commit-config.yaml` добавлен аргумент --fix).
Поэтому просто запустить повторно, исправленные автоматически файлы должны пройти проверку.
* запустить линтер отдельно можно командой `pre-commit run` (для файлов, добавленных к коммиту) или для всех файлов проекта `pre-commit run --all-files` 


## Конфигурация

Параметры для работы приложения задаются в `help_personally/.env`.

Образец файла с переменными окружениями   `help_personally/.env.example`

