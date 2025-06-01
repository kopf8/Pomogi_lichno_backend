"""Модель для фотографий семьи."""

from django.db import models  # type:ignore
from django.conf import settings

from .family_card import FamilyCard


class FamilyImage(models.Model):
    """Изображения семьи."""

    family = models.ForeignKey(
        FamilyCard,
        related_name='images',
        on_delete=models.CASCADE,
    )
    image = models.ImageField(
        upload_to=settings.FAMILY_IMAGES_FOLDER,
    )
    order = models.PositiveBigIntegerField(
        default=0,
        help_text='Позиция изображения в списке',
    )

    class Meta:
        ordering = ('order',)
        unique_together = ('family', 'image')
        verbose_name = 'Семья – изображение'
        verbose_name_plural = 'Семья – изображения'

    def __str__(self):
        """Строковое представление."""
        return f'Изображение семьи с id {self.id}'
