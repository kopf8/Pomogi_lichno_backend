"""Модель для фотографий семьи."""

from django.db import models
from django.conf import settings

from .family_card import FamilyCard
from backend.constants import SHORT_TEXT_MAX_LENGTH


class FamilyImage(models.Model):
    """Изображения семьи."""

    family = models.ForeignKey(
        FamilyCard,
        verbose_name=FamilyCard._meta.verbose_name,
        related_name='images',
        on_delete=models.CASCADE,
    )
    image = models.ImageField(
        verbose_name='Изображение',
        upload_to=settings.FAMILY_IMAGES_FOLDER,
    )
    title = models.CharField(
        verbose_name='Заголовок',
        max_length=SHORT_TEXT_MAX_LENGTH,
        blank=False,
    )
    link = models.URLField(verbose_name='Ссылка', blank=True, null=True)

    class Meta:
        ordering = ('id',)
        unique_together = ('family', 'image')
        verbose_name = 'Семья – изображение'
        verbose_name_plural = 'Семья – изображения'

    def __str__(self):
        """Строковое представление."""
        return f'Изображение семьи с id {self.id}'
