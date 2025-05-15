from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import validate_email, MinValueValidator, MaxValueValidator
from phonenumber_field.validators import validate_international_phonenumber

from backend.validators import validate_telegram_url, validate_vk_url, validate_youtube_url


class Contacts(models.Model):
    CONTACT_TYPE_CHOICES = [
        ('phone', 'Телефон'),
        ('email', 'Электронная почта'),
        ('address', 'Адрес'),
        ('telegram', 'Телеграм'),
        ('vk', 'ВКонтакте'),
        ('youtube', 'YouTube'),
    ]

    contact_type = models.CharField(
        'Тип контакта', choices=CONTACT_TYPE_CHOICES, max_length=20
    )
    label = models.CharField('Подпись', max_length=100)
    details = models.JSONField('Детали', default=list, blank=True)

    latitude = models.DecimalField(
        'Широта', max_digits=9, decimal_places=6,
        null=True, blank=True,
        validators=[MinValueValidator(-90), MaxValueValidator(90)],
    )
    longitude = models.DecimalField(
        'Долгота', max_digits=9, decimal_places=6,
        null=True, blank=True,
        validators=[MinValueValidator(-180), MaxValueValidator(180)],
    )

    class Meta:
        verbose_name = 'Контакт'
        verbose_name_plural = 'Контакты'

    def __str__(self):
        return f"{self.get_contact_type_display()}: {self.label}"

    def clean(self):
        """Валидация содержимого details в зависимости от типа"""
        if not isinstance(self.details, list):
            raise ValidationError({'details': 'Поле должно быть списком строк.'})

        if not self.details:
            raise ValidationError({'details': 'Поле не должно быть пустым.'})

        if self.contact_type != 'address' and (self.latitude or self.longitude):
            raise ValidationError(
                'Координаты (широта и долгота) можно указывать только для типа "Адрес".'
            )

        errors = []

        for item in self.details:
            if not isinstance(item, str):
                errors.append(f'Недопустимый тип элемента: {item} (ожидается строка)')
                continue

            if self.contact_type == 'phone':
                try:
                    validate_international_phonenumber(item)
                except ValidationError:
                    errors.append(f'Невалидный номер телефона: {item}')
            elif self.contact_type == 'email':
                try:
                    validate_email(item)
                except ValidationError:
                    errors.append(f'Невалидный email: {item}')
            elif self.contact_type == 'telegram':
                validate_telegram_url(item)
            elif self.contact_type == 'vk':
                validate_vk_url(item)
            elif self.contact_type == 'youtube':
                validate_youtube_url(item)

        if errors:
            raise ValidationError({'details': errors})
