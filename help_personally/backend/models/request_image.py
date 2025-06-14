"""Модель для фотографий завершения сбора средств."""

from django.db import models  # type:ignore
from django.conf import settings

from .family_request import FamilyRequest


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
