"""Изображение в галерее 'Нас поддерживают' на странице 'О фонде'."""

from django.db import models
from django.conf import settings

from backend.models import Gallery
from backend.constants import NAME_MAX_LENGTH, URL_MAX_LENGTH


class GalleryImage(models.Model):
    """Изображение в галерее 'Нас поддерживают' на странице 'О фонде'."""

    gallery = models.ForeignKey(
        Gallery,
        verbose_name=Gallery._meta.verbose_name,
        related_name='images',
        on_delete=models.CASCADE,
    )
    image_file = models.ImageField(
        verbose_name='Изображение',
        upload_to=settings.GALLERY_IMAGES_FOLDER,
    )
    link = models.URLField(
        max_length=URL_MAX_LENGTH,
        verbose_name='Ссылка на сайт',
        blank=True,
    )
    title = models.CharField(
        verbose_name='Название организации',
        max_length=NAME_MAX_LENGTH,
        blank=True,
    )

    class Meta:
        ordering = ('id',)
        verbose_name = 'Изображение в галерее "Нас поддерживают"'
        verbose_name_plural = 'Изображения в галерее "Нас поддерживают"'

    def __str__(self):
        return f'{self.title}'
