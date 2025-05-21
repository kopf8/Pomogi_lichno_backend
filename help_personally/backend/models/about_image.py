from django.db import models
from django.conf import settings

from backend.validators import validate_image_size


class AboutImage(models.Model):
    """Модель для изображения в блоке о фонде"""

    image = models.ImageField(
        'Изображение',
        upload_to=settings.ABOUT_LARGE_IMAGE_FOLDER,
        validators=[validate_image_size],
    )
    uploaded_at = models.DateTimeField('Дата загрузки', auto_now_add=True)
    image_size = models.PositiveIntegerField(
        'Размер изображения', editable=False, null=True
    )

    class Meta:
        ordering = ('-uploaded_at',)
        verbose_name = 'Изображение'
        verbose_name_plural = 'Изображения'

    def __str__(self):
        return self.image.name
