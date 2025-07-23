from django.db import models


class Settings(models.Model):
    """Настройки в формате key=value."""

    FRONTEND = 'frontend'
    BACKEND = 'backend'
    CHOICES = (
        (FRONTEND, 'Для фронтенда'),
        (BACKEND, 'Для бэкенда'),
    )
    key = models.CharField('Ключ', max_length=100, unique=True)
    value = models.CharField('Значение', max_length=255)
    scope = models.CharField('Бэк/Фронт', max_length=20, choices=CHOICES)

    class Meta:
        """Настройки."""

        verbose_name = 'Настройка'
        verbose_name_plural = 'Настройки'
        ordering = ('scope', 'key')

    def __str__(self):
        return f'{self.scope}:{self.key}={self.value}'
