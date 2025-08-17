# Pomogi_lichno_backend

##  Технологии
* Django 5.2
* Python 3.12
* DRF (Django REST Framework)

## Сборка и запуск (На Mac, Linux)

```
 git clone https://github.com/OksShubina/Pomogi_lichno_backend.git
 cd Pomogi_lichno_backend
 git checkout develop
 python3.12 -m venv .venv
 source .venv/bin/activate
 pip install -r requirements.txt 
 pre-commit install
 cd help_personally
 cp .env.example .env
 mkdir database
 python manage.py migrate
 python manage.py runserver
```
* Если при коммите линтер Ruff выдал ошибки, то некоторые из них исправит(в `.pre-commit-config.yaml` добавлен аргумент --fix).
Поэтому просто запустите повторно, исправленные автоматически файлы должны пройти проверку.
* запустить линтер отдельно можно командой `pre-commit run` (для файлов, добавленных к коммиту) или для всех файлов проекта `pre-commit run --all-files`
*  Для показа изменений при ошибках запустите `pre-commit run --show-diff-on-failure`
*  `pre-commit run --help` покажет осталные доступные опции. 

## Тестирование локально перед применением изменений в основную ветку  
`python manage.py makemigrations --check` не должно ничего возвращать
`mypy . ` # запуск из корня проекта. не должно ничего возвращать
`python manage.py test` # все тесты должны проходить успешно

## Сборка docker-образа для деплоя
docker buildx build -t LOCAL/pomogi-lichno-backend:1.0.0 .


## Конфигурирование
Чувствительные переменные для работы приложения задаются в `help_personally/.env`.
Образец файла с переменными окружениями   `help_personally/.env.example`

Значения по-умолчанию для многих функций заданы в константах:
* backend/constants.py
* api/constants.py