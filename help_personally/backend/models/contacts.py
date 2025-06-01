from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import (
    validate_email,
    MinValueValidator,
    MaxValueValidator,
    URLValidator,
)
from phonenumber_field.validators import validate_international_phonenumber

from backend.validators import (
    validate_telegram_url,
    validate_vk_url,
    validate_youtube_url,
    validate_ok_url,
)
from backend.constants import (
    CoordinateConstants,
    ContactsConstants,
)


class Contacts(models.Model):
    """Модель для хранения контактной информации.

    Поддерживает различные типы контактов (телефон, email, соцсети, адрес и текст),
    подписи к ним, список значений (деталей) и, при необходимости, ссылку (для типа 'link').

    Атрибуты:
        type: str - Тип контакта, выбирается из предопределённого списка.
        title: str - Заголовок к контакту (например, 'Техническая поддержка').
        details: list[str] - Список значений (например, номера телефонов или email).
        url: str - Ссылка, используется только при типе 'link'.
    """

    CONTACT_TYPE_CHOICES = [
        ('phone', 'Телефон'),
        ('email', 'Электронная почта'),
        ('address', 'Адрес'),
        ('link', 'Ссылка'),
        ('text', 'Текст'),
    ]

    CONTACT_VALIDATORS = {
        'phone': validate_international_phonenumber,
        'email': validate_email,
        'link': URLValidator(),
    }

    type = models.CharField(
        'Тип контакта',
        choices=CONTACT_TYPE_CHOICES,
        max_length=ContactsConstants.MAX_LENGTH_LABEL_CONTACT_TYPE,
    )
    title = models.CharField('Подпись', max_length=ContactsConstants.MAX_LENGTH_LABEL)
    details = models.JSONField(
        'Детали',
        default=list,
        blank=True,
        help_text=ContactsConstants.HELP_TEXT_DETAILS,
    )
    url = models.URLField('Ссылка', blank=True)

    class Meta:
        verbose_name = 'Контакт'
        verbose_name_plural = 'Контакты'

    def __str__(self):
        return f'{self.get_type_display()}: {self.title}'

    def clean(self):
        """Валидация полей.

        - 'details' должен быть непустым списком строк (кроме 'address').
        - Применяет валидаторы к каждому элементу списка, если нужно.
        - Для типа 'link' поле 'url' обязательно и должно быть валидным URL.
        """
        errors = {}

        # Проверка details
        if not isinstance(self.details, list):
            errors['details'] = 'Поле должно быть списком строк.'
        elif not self.details:
            errors['details'] = 'Поле не должно быть пустым.'
        else:
            validator = self.CONTACT_VALIDATORS.get(self.type)
            item_errors = []
            for item in self.details:
                if not isinstance(item, str):
                    item_errors.append(
                        f'Недопустимый тип элемента: {item} (ожидается строка)'
                    )
                    continue
                if validator:
                    try:
                        validator(item)
                    except ValidationError as error:
                        item_errors.append(str(error))
            if item_errors:
                errors['details'] = item_errors

        # Проверка url
        if self.type == 'link':
            if not self.url:
                errors['url'] = 'Поле обязательно для типа "Ссылка".'
            else:
                try:
                    URLValidator()(self.url)
                except ValidationError as error:
                    errors['url'] = str(error)

        if errors:
            raise ValidationError(errors)
