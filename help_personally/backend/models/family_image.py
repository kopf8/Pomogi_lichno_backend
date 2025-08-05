"""Модель для фотографий семьи."""

from django.db import models
from django.conf import settings
from PIL import UnidentifiedImageError

from .family_card import FamilyCard
from backend.constants import LimitTextFieldConst
from backend.utils_images import process_image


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
        max_length=LimitTextFieldConst.SHORT_TEXT_MAX_LENGTH,
        blank=False,
    )

    class Meta:
        ordering = ('id',)
        unique_together = ('family', 'image')
        verbose_name = 'Фото для карточки семьи'
        verbose_name_plural = 'Фото для карточек семей'

    def __str__(self):
        """Строковое представление."""
        return f'Изображение семьи с id {self.id}'

    def save(self, *args, **kwargs):
        if self.image and (not self.pk or 'update_fields' in kwargs):
            try:
                content_file, name = process_image(self.image)
                self.image.save(name, content_file, save=False)
            except (OSError, UnidentifiedImageError) as err:
                raise ValueError('Фотографию не удалось обработать!') from err
        super().save(*args, **kwargs)
