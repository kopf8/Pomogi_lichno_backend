FROM python:3.12-alpine
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
COPY . app
RUN apk update && apk add --no-cache git font-dejavu ca-certificates postgresql-dev
RUN pip install --no-cache-dir -r app/requirements.txt
WORKDIR /app
RUN cp /app/devops/docker-compose-entrypoint.sh /app && chmod 755 /app/docker-compose-entrypoint.sh
RUN cp /app/devops/sync_yookassa_payments.sh /etc/periodic/daily/sync_yookassa_payments.sh && chmod +x /etc/periodic/daily/sync_yookassa_payments.sh
RUN mkdir -p help_personally/database
RUN python help_personally/manage.py makemigrations --check
RUN python help_personally/manage.py migrate
RUN mypy help_personally --no-warn-unused-ignores
RUN cd help_personally && python manage.py test
RUN rm -rf help_personally/database
ENTRYPOINT ["/app/docker-compose-entrypoint.sh"]