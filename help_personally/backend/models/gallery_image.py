"""Изображение в галерее 'Нас поддерживают' на странице 'О фонде'."""

from django.db import models
from django.conf import settings

from backend.models import Gallery


class GalleryImage(models.Model):
    """Изображение в галерее 'Нас поддерживают' на странице 'О фонде'."""

    gallery = models.ForeignKey(
        Gallery,
        related_name='images',
        on_delete=models.CASCADE,
    )
    image_file = models.ImageField(
        upload_to=settings.GALLERY_IMAGES_FOLDER,
    )
    order = models.PositiveIntegerField(
        default=0,
    )

    class Meta:
        ordering = ('order',)
        verbose_name = 'Изображение в галерее "Нас поддерживают"'
        verbose_name_plural = 'Изображения в галерее "Нас поддерживают"'

    def __str__(self):
        return f'{self.gallery.title} — image {self.order}'
