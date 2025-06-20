"""Ссылки на видео из группы ВК."""

from datetime import datetime
from django.db import models
from django.conf import settings
from backend.models.mixins import CreatedUpdatedMixin

from backend.constants import NAME_MAX_LENGTH



class VkVideoLink(CreatedUpdatedMixin):
    """Вы помогли этим детям - ссылка на видео из группы VK, подсчет кликов."""

    title = models.CharField(verbose_name='Заголовок', max_length=NAME_MAX_LENGTH)
    link = models.URLField('Ссылка на видео', unique=True)
    order = models.PositiveIntegerField(
        verbose_name='Позиция',
        help_text='Позиция изображения в списке',
        default=0,
    )
    uploaded_at = models.DateField(
        verbose_name='Дата загрузки',
        default=datetime.now,
    )
    count = models.PositiveIntegerField(
        verbose_name='Счетчик просмотров',
        default=0,
    )
    thumbnail_preview = models.ImageField(
        'Превью', upload_to=settings.VK_VIDEO_THUMBNAILS_FOLDER, blank=True
    )

    class Meta:
        ordering = (
            'order',
            '-created_at',
        )
        verbose_name = '"Вы помогли этим детям" - VK видео ссылка'
        verbose_name_plural = '"Вы помогли этим детям" - VK видео ссылки'

    def __str__(self):
        return f'{self.title} — video {self.order}'
