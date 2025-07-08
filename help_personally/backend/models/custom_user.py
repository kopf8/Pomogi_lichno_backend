"""Модель кастомного пользователя, на случай внедрения регистрации."""

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MaxLengthValidator

from backend.validators import (
    validate_username,
    MaxLengthPasswordValidator,
)
from backend.constants import (
    NAME_MAX_LENGTH,
    PASSWORD_MAX_LENGTH,
)
from .mixins import UserFieldsMixin


class CustomUser(UserFieldsMixin, AbstractUser):
    """Модель пользователя."""

    username = models.CharField(
        verbose_name='Логин',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина логина не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_username,
        ),
        unique=True,
        blank=True,
    )
    password = models.CharField(
        max_length=PASSWORD_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                PASSWORD_MAX_LENGTH,
                f'Длина пароля не может быть больше {PASSWORD_MAX_LENGTH} символов.',
            ),
            MaxLengthPasswordValidator,
        ),
        verbose_name='Пароль',
        blank=True,
    )

    class Meta:
        """Настройки."""

        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ('username',)

    def __str__(self):
        """Строковое представление."""
        return self.username
