"""Валидаторы."""

import re  # type:ignore
from urllib.parse import urlparse

from django.core.exceptions import ValidationError  # type:ignore
from django.core.validators import URLValidator

from .constants import (
    NAME_MAX_LENGTH,
    EMAIL_MAX_LENGTH,
    PASSWORD_MAX_LENGTH,
    DomainNames,
    MAX_FILE_SIZE,
)


def validate_username(username):
    """Проверка имени."""
    if len(username) > NAME_MAX_LENGTH:
        raise ValidationError(
            f'Длина имени не должна превышать {NAME_MAX_LENGTH} символов.'
        )
    if not re.fullmatch(r'^[\w.-]+$', username):
        raise ValidationError('Имя содержит недопустимые символы.')
    return username


def validate_email(email):
    """Проверка email."""
    if len(email) > EMAIL_MAX_LENGTH:
        raise ValidationError(
            f'Длина емайла не должна превышать {EMAIL_MAX_LENGTH} символов.'
        )
    return email


class MaxLengthPasswordValidator:
    """Максимальная длина пароля."""

    def __init__(self, max_length=PASSWORD_MAX_LENGTH):
        """Установка максимальной длины."""
        self.max_length = max_length

    def validate(self, password, user=None):
        """Валидация."""
        if len(password) > self.max_length:
            raise ValidationError(
                f'Длина пароля не должна превышать {self.max_length} символов.'
            )

    def get_help_text(self):
        """Справка."""
        return f'Длина пароля не должна превышать {self.max_length} символов.'


def validate_social_url(value, expected_domain, service_name):
    if not value or not value.strip():
        raise ValidationError(f'Ссылка на {service_name} не может быть пустой.')

    URLValidator()(value)
    parsed = urlparse(value)
    if parsed.netloc.lower() != expected_domain.lower():
        raise ValidationError(f'Ссылка должна вести на "{expected_domain}".')


def validate_telegram_url(value):
    validate_social_url(value, *DomainNames.TELEGRAM)


def validate_vk_url(value):
    validate_social_url(value, *DomainNames.VK)


def validate_youtube_url(value):
    validate_social_url(value, *DomainNames.YOUTUBE)


def validate_ok_url(value):
    validate_social_url(value, *DomainNames.OK)


def validate_pdf_size(value):
    filesize = value.size
    if filesize > MAX_FILE_SIZE:
        raise ValidationError('Максимальный размер файла для загрузки = 50MB')
