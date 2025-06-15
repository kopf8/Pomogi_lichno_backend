"""Элемент-галерея 'Нас поддерживают' на странице 'О фонде'."""

from django.db import models

from backend.constants import NAME_MAX_LENGTH


class Gallery(models.Model):
    """Элемент-галерея 'Нас поддерживают' на странице 'О фонде'."""

    title = models.CharField(verbose_name='Заголовок', max_length=NAME_MAX_LENGTH)
    description = models.TextField(verbose_name='Описание', blank=True)

    class Meta:
        verbose_name = 'Галерея "Нас поддерживают"'
        verbose_name_plural = 'Галереи "Нас поддерживают"'

    def __str__(self):
        return self.title
