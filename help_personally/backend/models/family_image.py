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
