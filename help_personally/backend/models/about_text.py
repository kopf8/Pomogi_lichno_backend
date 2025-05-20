from django.db import models
from mdeditor.fields import MDTextField

from backend.constants import AboutConstants


class AboutText(models.Model):
    """Текст на странице 'О фонде'."""

    text = MDTextField(
        f'Текст "О фонде" в формате markdown; максимум '
        f'{AboutConstants.MAX_LENGTH_TEXT} символов',
        max_length=AboutConstants.MAX_LENGTH_TEXT,
        default=AboutConstants.DEFAULT_TEXT,
    )

    class Meta:
        verbose_name = 'О фонде'
        verbose_name_plural = 'О фонде'

    def __str__(self):
        return self.text[:50]
