from django.db import models

from backend.constants import (
    DomainNames,
    SocialLinkConstants,
)
from backend.validators import validate_social_url


class SocialLink(models.Model):
    """Модель для социальных сетей."""

    ICON_CHOICES = [
        ('TelegramIcon', 'telegram'),
        ('YoutubeIcon', 'youtube'),
        ('VkIcon', 'vk'),
        ('OkIcon', 'ok'),
    ]

    label = models.CharField('Подпись', max_length=SocialLinkConstants.MAX_LENGTH_LABEL)
    link = models.URLField('Ссылка')
    icon = models.CharField(
        'Иконка', max_length=SocialLinkConstants.MAX_LENGTH_ICON,
        choices=ICON_CHOICES,
    )

    class Meta:
        verbose_name = 'Социальная ссылка'
        verbose_name_plural = 'Социальные ссылки'

    def __str__(self):
        return self.label

    def clean(self):
        """Валидирует поле `link` в зависимости от значения `icon`."""
        icon_validators = {
            'TelegramIcon': DomainNames.TELEGRAM,
            'YoutubeIcon': DomainNames.YOUTUBE,
            'VkIcon': DomainNames.VK,
            'OkIcon': DomainNames.OK,
        }
        domain_data = icon_validators.get(self.icon)
        if domain_data:
            validate_social_url(self.link, *domain_data)
