from django.db import models
from django.conf import settings

from backend.validators import validate_image_size
from backend.models.mixins import CreatedUpdatedMixin


class AboutImage(CreatedUpdatedMixin):
    """Модель для изображения в блоке о фонде"""

    image = models.ImageField(
        'Изображение',
        upload_to=settings.ABOUT_LARGE_IMAGE_FOLDER,
        validators=[validate_image_size],
    )
    image_size = models.PositiveIntegerField(
        'Размер изображения', editable=False, null=True
    )

    class Meta:
        ordering = ('-created_at',)
        verbose_name = 'Изображение'
        verbose_name_plural = 'Изображения'

    def __str__(self):
        return self.image.name
