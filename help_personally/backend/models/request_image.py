"""Модель для фотографий завершения сбора средств."""

from django.db import models
from django.conf import settings
from PIL import UnidentifiedImageError

from .family_request import FamilyRequest
from backend.utils_images import process_image


class RequestImage(models.Model):
    """Изображения успешного завершения сбора средств."""

    request = models.ForeignKey(
        FamilyRequest,
        verbose_name=FamilyRequest._meta.verbose_name,
        related_name='images',
        on_delete=models.CASCADE,
    )
    image = models.ImageField(
        verbose_name='Изображение',
        upload_to=settings.REQUESTS_REPORTS_PHOTOS_FOLDER,
    )

    class Meta:
        unique_together = ('request', 'image')
        verbose_name = 'Кому помогли – изображение'
        verbose_name_plural = 'Кому помогли – изображения'

    def __str__(self):
        """Строковое представление."""
        return f'Изображение на странице Кому помогли с id {self.id}'

    def save(self, *args, **kwargs):
        if self.image and (not self.pk or 'update_fields' in kwargs):
            try:
                content_file, name = process_image(self.image)
                self.image.save(name, content_file, save=False)
            except (OSError, UnidentifiedImageError) as err:
                raise ValueError('Фотографию не удалось обработать!') from err
        super().save(*args, **kwargs)
