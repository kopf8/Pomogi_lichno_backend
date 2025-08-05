from django.db import models
from django.conf import settings

from backend.validators import validate_image_size
from backend.models.mixins import CreatedUpdatedMixin
from backend.constants import AboutImageConst


class AboutImage(CreatedUpdatedMixin):
    """Модель для изображения в блоке о фонде"""

    title = models.CharField(
        'Название', max_length=AboutImageConst.MAX_LENGTH_TITLE, null=True
    )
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
        verbose_name = 'Фото для страницы О Фонде'
        verbose_name_plural = 'Фото для страницы О Фонде'

    def __str__(self):
        return self.image.name
2