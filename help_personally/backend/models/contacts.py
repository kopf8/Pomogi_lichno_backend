from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import (
    validate_email,
    MinValueValidator,
    MaxValueValidator,
)
from phonenumber_field.validators import validate_international_phonenumber
from mdeditor.fields import MDTextField

from backend.validators import (
    validate_telegram_url,
    validate_vk_url,
    validate_youtube_url,
    validate_ok_url,
)
from backend.constants import (
    CoordinateConstants,
    ContactsConstants,
    QuestionBlockConstants,
)


class Contacts(models.Model):
    """Модель для хранения контактной информации.

    Поддерживает различные типы контактов (телефон, email, соцсети и адрес),
    подписи к ним, список значений (деталей) и, при необходимости,
    координаты (широту и долготу) для отображения на карте.

    Атрибуты:
        contact_type: str - Тип контакта, выбирается из предопределённого списка.
        label: str - Подпись к контакту (например, 'Техническая поддержка').
        details: list[str] - Список значений (например, номера телефонов или URL).
        latitude: Decimal - Широта для типа 'address'.
        longitude: Decimal - Долгота для типа 'address'.
    """

    CONTACT_TYPE_CHOICES = [
        ('phone', 'Телефон'),
        ('email', 'Электронная почта'),
        ('address', 'Адрес'),
        ('telegram', 'Телеграм'),
        ('vk', 'ВКонтакте'),
        ('youtube', 'YouTube'),
        ('ok', 'Одноклассники'),
    ]

    CONTACT_VALIDATORS = {
        'phone': validate_international_phonenumber,
        'email': validate_email,
        'telegram': validate_telegram_url,
        'vk': validate_vk_url,
        'youtube': validate_youtube_url,
        'ok': validate_ok_url,
    }

    contact_type = models.CharField(
        'Тип контакта',
        choices=CONTACT_TYPE_CHOICES,
        max_length=ContactsConstants.MAX_LENGTH_LABEL_CONTACT_TYPE,
    )
    label = models.CharField('Подпись', max_length=ContactsConstants.MAX_LENGTH_LABEL)
    details = models.JSONField(
        'Детали',
        default=list,
        blank=True,
        help_text=ContactsConstants.HELP_TEXT_DETAILS,
    )

    latitude = models.DecimalField(
        'Широта',
        max_digits=CoordinateConstants.MAX_DIGITS,
        decimal_places=CoordinateConstants.DECIMAL_PLACES,
        null=True,
        blank=True,
        validators=[
            MinValueValidator(CoordinateConstants.LATITUDE_MIN),
            MaxValueValidator(CoordinateConstants.LATITUDE_MAX),
        ],
    )
    longitude = models.DecimalField(
        'Долгота',
        max_digits=CoordinateConstants.MAX_DIGITS,
        decimal_places=CoordinateConstants.DECIMAL_PLACES,
        null=True,
        blank=True,
        validators=[
            MinValueValidator(CoordinateConstants.LONGITUDE_MIN),
            MaxValueValidator(CoordinateConstants.LONGITUDE_MAX),
        ],
    )

    class Meta:
        verbose_name = 'Контакт'
        verbose_name_plural = 'Контакты'

    def __str__(self):
        return f'{self.get_contact_type_display()}: {self.label}'

    def clean(self):
        """Валидация полей.

        - Проверяет, что 'details' является непустым списком строк.
        - Применяет соответствующий валидатор (email, телефон, URL соцсети и т.д.)
          к каждому элементу списка 'details'.
        - Если тип контакта не 'address', координаты не должны быть указаны.
        """
        if not isinstance(self.details, list):
            raise ValidationError({'details': 'Поле должно быть списком строк.'})
        if not self.details:
            raise ValidationError({'details': 'Поле не должно быть пустым.'})
        if self.contact_type != 'address' and (self.latitude or self.longitude):
            raise ValidationError(
                'Координаты (широта и долгота) можно указывать только для типа "Адрес".'
            )
        errors = []
        validator = self.CONTACT_VALIDATORS.get(self.contact_type)
        for item in self.details:
            if not isinstance(item, str):
                errors.append(f'Недопустимый тип элемента: {item} (ожидается строка)')
                continue
            if validator:
                try:
                    validator(item)
                except ValidationError as error:
                    errors.append(str(error))
        if errors:
            raise ValidationError({'details': errors})


class QuestionBlock(models.Model):
    """Модель для блока с вопросом и описанием.

    Используется для отображения заголовка и markdown-контента
    в разделе 'У вас есть вопросы?' или аналогичных информационных блоках.
    Атрибуты:
        label: str - Заголовок блока.
        content: str - Контент блока в формате Markdown.
    """

    label = models.CharField(
        'Заголовок', max_length=QuestionBlockConstants.MAX_LENGTH_LABEL
    )
    content = MDTextField('Контент (markdown)')

    class Meta:
        verbose_name = 'Блок вопросов'
        verbose_name_plural = 'Блоки вопросов'

    def __str__(self):
        return self.label
