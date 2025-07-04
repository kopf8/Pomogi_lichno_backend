from django.core.exceptions import ValidationError
from django.db import models
from backend.constants import SocialLinkConstants


class ShareLink(models.Model):
    """Модель кнопки-иконки для "Поделиться".

    Поля:
    - label: подпись кнопки
    - icon: иконка соц.сети/мессенджера
    - link: ссылка для "поделиться" в зависимости от иконки,
      значение подставляется автоматически при сохранении объекта модели
    - count: количество поделившихся."""

    ICON_CHOICES = {
        'telegram': 'Telegram',
        'vk': 'VK',
        'whatsapp': 'WhatsApp',
    }

    LINK_CHOICES = {
        'telegram': 'https://telegram.me/share/url?url={url}',
        'vk': 'https://vk.com/share.php?url={url}',
        'whatsapp': 'whatsapp://send?text={url}',
    }

    label = models.CharField(
        'Подпись',
        max_length=SocialLinkConstants.MAX_LENGTH_LABEL,
        blank=False,
        null=False,
    )
    icon = models.CharField(
        'Иконка соцсети/мессенджера',
        max_length=SocialLinkConstants.MAX_LENGTH_ICON,
        choices=ICON_CHOICES,
        blank=False,
        null=False,
        unique=True,
    )
    link = models.CharField(
        'Ссылка для "поделиться"',
        max_length=SocialLinkConstants.MAX_LENGTH_LINK,
        blank=True,
    )
    count = models.IntegerField(
        'Количество поделившихся',
        default=0,
        blank=False,
        null=False,
    )

    class Meta:
        verbose_name = 'Иконка и ссылка для "Поделиться"'
        verbose_name_plural = 'Иконки и ссылки для "Поделиться"'
        ordering = ('id',)

    def save(self, *args, **kwargs):
        if not self.link:
            self.link = self.LINK_CHOICES[self.icon]
        super().save(*args, **kwargs)

    def clean(self):
        if self.icon not in self.LINK_CHOICES:
            raise ValidationError(
                'Для выбранной иконки не задан шаблон ссылки для "Поделиться";'
                ' пожалуйста, укажите ссылку вручную'
            )

    def __str__(self):
        return self.label
