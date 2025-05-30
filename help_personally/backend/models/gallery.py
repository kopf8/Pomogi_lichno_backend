"""Элемент-галерея 'Нас поддерживают' на странице 'О фонде'."""

from django.db import models

from backend.constants import NAME_MAX_LENGTH


class Gallery(models.Model):
    """Элемент-галерея 'Нас поддерживают' на странице 'О фонде'."""

    title = models.CharField(max_length=NAME_MAX_LENGTH)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.title
