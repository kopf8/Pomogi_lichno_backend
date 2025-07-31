#!/bin/sh
/usr/sbin/crond
python help_personally/manage.py migrate
python help_personally/manage.py collectstatic --clear --no-input
python help_personally/manage.py createsuperuser --no-input
cd help_personally
gunicorn --capture-output --enable-stdio-inheritance --access-logfile "-" -b 0.0.0.0:8000 help_personally.wsgi:application
