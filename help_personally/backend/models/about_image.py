from django.db import models
from django.conf import settings


class AboutLargeImage(models.Model):
    name = models.CharField('Название',max_length=20)
    image = models.ImageField('Изображение',upload_to=settings.ABOUT_LARGE_IMAGE_FOLDER)
    image_size = models.CharField('Размер',max_length=10)
    image_format = models.CharField('Формат',max_length=10)
    uploaded_at = models.DateTimeField('Дата загрузки',auto_now_add=True)
