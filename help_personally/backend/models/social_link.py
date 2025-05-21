from django.db import models


class SocialLink(models.Model):

    ICON_CHOICES = [
        ('TelegramIcon', 'telegram'),
        ('YoutubeIcon', 'youtube'),
        ('VkIcon', 'vk'),
        ('OkIcon', 'ok'),
    ]

    label = models.CharField('Подпись', max_length=255)
    link = models.URLField('Ссылка')
    icon = models.CharField(
        'Иконка', max_length=100,
        choices=ICON_CHOICES,
    )

    class Meta:
        verbose_name = 'Социальная ссылка'
        verbose_name_plural = 'Социальные ссылки'

    def __str__(self):
        return self.label
