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

## Тестирование своего локально кода перед PullRequest
`python manage.py makemigrations --check` не должно ничего возвращать
`mypy . --no-warn-unused-ignores` # не должно ничего возвращать
`python manage.py test` # все тесты должны проходить успешно

## Deploy проекта

При пушах в ветку `main`: https://pl.rassokha.pro

При пушах в ветку `develop`: https://pl.rassokha.pro:8000

Для развертывания используем docker-compose. Образы храним в Nexus-репозитории проекта: 
https://pl.rassokha.pro:8081/ 

Версией контейнера является числовой номер GITHUB_RUN_ID. Также в контейнер прокидываются
следующие переменные окружения, по которым можно идентифицировать "А с какой сборкой мы сейчас работаем?":
* VERSION #GITLAB_RUN_ID
* GITHUB_ACTOR #кто сделал коммит, запустивший  workflow
* GITHUB_REF_NAME #из какой ветки был сделан Merge
* GITHUB_COMMIT_SHA #из какого коммита был сделан Merge

### Что сохраняется после замены версии или перезапуска контейнера
* папка uploads, т.е. то что загрузили в Админке и затем по /media запрашиваем
* база данных sqlite

_staticfiles каждый раз собирается заново_ 

## Просмотр логов 
Для просмотра логов в реальном времени используйте этот веб-ресурс: https://pl.rassokha.pro:8888/
Логи не сохраняются! Вы их видите и можете по ним искать, пока открыт интерфейс dozzle. 
Архивные логи пока не посмотреть. 

Смотрите контейнеры пользователя `deploy`:
* nginx (через него проходят все запросы и SSL-терминация)
* backend-dev (Django на порту :8000)
* backend-prod (Django на порту :443)

 

## Конфигурация
Параметры для работы приложения задаются в `help_personally/.env`.
Образец файла с переменными окружениями   `help_personally/.env.example`

