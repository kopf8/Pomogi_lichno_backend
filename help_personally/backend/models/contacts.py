from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import EmailValidator


class Contacts(models.Model):
    phone = PhoneNumberField('Телефон', region='RU', blank=True)
    email = models.EmailField('Почта', blank=True, validators=[EmailValidator()])
    telegram = models.URLField('Telegram', max_length=255, blank=True)
    youtube = models.URLField('YouTube', max_length=255, blank=True)
    vk = models.URLField('ВКонтакте', max_length=255, blank=True)
    ok = models.URLField('Одноклассники', max_length=255, blank=True)

    class Meta:
        verbose_name = 'Контакт'
        verbose_name_plural = 'Контакты'

    def __str__(self):
        return f'Контакт: {self.email or self.phone or "Без данных"}'
