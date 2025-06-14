from django.db import models
from django.conf import settings
from mdeditor.fields import MDTextField
from django.urls import reverse

from backend.constants import BLOG_TITLE_MAX_LENGTH
from backend.models.mixins import CreatedUpdatedMixin


class Blog(CreatedUpdatedMixin):
    title = models.CharField('Заголовок', max_length=BLOG_TITLE_MAX_LENGTH)
    image = models.ImageField('Изображение', upload_to=settings.BLOG_IMAGES_FOLDER)
    text = MDTextField('Статья')
    link = models.URLField('Ссылка на статью')

    class Meta:
        ordering = ('-created_at',)
        verbose_name = 'Блог'
        verbose_name_plural = 'Блог'

    def get_absolute_url(self):
        return reverse('api:blog-detail', args=[self.id])

    def __str__(self):
        return self.title
