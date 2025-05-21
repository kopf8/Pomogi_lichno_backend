"""Модель кастомного пользователя, на случай внедрения регистрации."""

from django.contrib.auth.models import AbstractUser  # type:ignore
from django.db import models  # type:ignore
from django.core.validators import MaxLengthValidator  # type:ignore

from backend.validators import (
    validate_username,
    MaxLengthPasswordValidator,
)
from backend.constants import (
    NAME_MAX_LENGTH,
    PASSWORD_MAX_LENGTH,
)
from .mixins import UserFieldsMixin


class Role(models.TextChoices):
    """Роли пользователя."""

    USER = 'user', 'Пользователь'
    ADMIN = 'admin', 'Администратор'
    MODERATOR = 'moderator', 'Модератор'


def get_role_max_length():
    """Длина поля роли."""
    return max(len(role[0]) for role in Role.choices)


ROLE_MAX_LENGTH = get_role_max_length()


class CustomUser(UserFieldsMixin, AbstractUser):
    """Модель пользователя."""

    username = models.CharField(
        verbose_name='Логин',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина логина не может быть больше {NAME_MAX_LENGTH}.',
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
                f'Длина пароля не может быть больше {PASSWORD_MAX_LENGTH}.',
            ),
            MaxLengthPasswordValidator,
        ),
        verbose_name='Пароль',
        blank=True,
    )
    role = models.CharField(
        verbose_name='Роль',
        choices=Role.choices,
        max_length=ROLE_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                ROLE_MAX_LENGTH,
                f'Длина роли не может быть больше {ROLE_MAX_LENGTH}.',
            ),
        ),
        default=Role.USER,
    )

    class Meta:
        """Настройки."""

        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ('username',)

    def __str__(self):
        """Строковое представление."""
        return self.username

    @property
    def is_superuser_or_admin(self):
        """Является ли пользователь суперпользователем или администратором."""
        self.refresh_from_db()
        return self.is_superuser or self.role == Role.ADMIN
