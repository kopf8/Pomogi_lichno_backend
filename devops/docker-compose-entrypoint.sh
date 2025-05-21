#!/bin/sh
python help_personally/manage.py migrate
python help_personally/manage.py collectstatic --clear --no-input
if [ -f /app/help_personally/database/db.sqlite3 ]; then echo "database already exist, skip createsuperuser."; else python help_personally/manage.py createsuperuser --no-input; fi
cd help_personally
gunicorn --capture-output --enable-stdio-inheritance --access-logfile "-" -b 0.0.0.0:8000 help_personally.wsgi:application
