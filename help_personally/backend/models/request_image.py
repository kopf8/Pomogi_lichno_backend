"""Модель для фотографий завершения сбора средств."""

from django.db import models  # type:ignore
from django.conf import settings

from .family_request import FamilyRequest


class RequestImage(models.Model):
    """Изображения успешного завершения сбора средств."""

    request = models.ForeignKey(
        FamilyRequest,
        related_name='images',
        on_delete=models.CASCADE,
    )
    image = models.ImageField(
        upload_to=settings.REQUESTS_REPORTS_PHOTOS_FOLDER,
    )

    class Meta:
        unique_together = ('request', 'image')
        verbose_name = 'Успешный сбор – изображение'
        verbose_name_plural = 'Успешный сбор – изображения'

    def __str__(self):
        """Строковое представление."""
        return f'Изображение результата сбора средств с id {self.id}'
