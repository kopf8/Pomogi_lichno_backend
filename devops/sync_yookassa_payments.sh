#!/bin/sh

cd /app/help_personally
python manage.py sync_yookassa --days 1
