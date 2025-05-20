FROM python:3.12-alpine
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
COPY . app
RUN pip install --no-cache-dir -r app/requirements.txt
WORKDIR /app
RUN cp /app/devops/docker-compose-entrypoint.sh /app && chmod 755 /app/docker-compose-entrypoint.sh
ENTRYPOINT ["/app/docker-compose-entrypoint.sh"]
