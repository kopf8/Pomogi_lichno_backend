from django.db import models
from django.utils.text import slugify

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

    SLUG_CHOICES = [
        ('telegram', 'Telegram'),
        ('youtube', 'YouTube'),
        ('vk', 'ВКонтакте'),
        ('ok', 'Одноклассники'),
    ]

    slug = models.CharField(
        'Слаг',
        max_length=SocialLinkConstants.MAX_LENGTH_SLUG,
        choices=SLUG_CHOICES,
        unique=True,
        help_text='Выберите из поддерживаемых slug (telegram, vk, youtube, ok)',
    )

    label = models.CharField('Подпись', max_length=SocialLinkConstants.MAX_LENGTH_LABEL)
    link = models.URLField('Ссылка')
    icon = models.CharField(
        'Иконка',
        max_length=SocialLinkConstants.MAX_LENGTH_ICON,
        choices=ICON_CHOICES,
    )

    slug = models.SlugField(
        'Слаг',
        max_length=50,
        unique=True,
        help_text='Уникальный слаг, например: vk, telegram',
    )

    class Meta:
        verbose_name = 'Социальная сеть'
        verbose_name_plural = 'Социальные сети'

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

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.icon.replace('Icon', ''))
        super().save(*args, **kwargs)
