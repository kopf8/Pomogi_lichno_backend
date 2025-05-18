"""Модель кастомного пользователя, на случай внедрения регистрации."""

from django.contrib.auth.models import AbstractUser  # type:ignore
from django.db import models  # type:ignore
from django.core.validators import (
    MaxLengthValidator,  # type:ignore
    RegexValidator,
)
from backend.validators import (
    validate_username,
    validate_email,
    MaxLengthPasswordValidator,
)
from backend.constants import (
    NAME_MAX_LENGTH,
    EMAIL_MAX_LENGTH,
    PASSWORD_MAX_LENGTH,
)


class Role(models.TextChoices):
    """Роли пользователя."""

    USER = 'user', 'Пользователь'
    ADMIN = 'admin', 'Администратор'
    MODERATOR = 'moderator', 'Модератор'


def get_role_max_length():
    """Длина поля роли."""
    return max(len(role[0]) for role in Role.choices)


ROLE_MAX_LENGTH = get_role_max_length()


class CustomUser(AbstractUser):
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
    email = models.EmailField(
        verbose_name='Емайл',
        max_length=EMAIL_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                EMAIL_MAX_LENGTH,
                f'Длина емайла не может быть больше {EMAIL_MAX_LENGTH}.',
            ),
            validate_email,
        ),
        unique=True,
    )
    first_name = models.CharField(
        verbose_name='Имя пользователя',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина имени не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
    )
    last_name = models.CharField(
        verbose_name='Фамилия',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина фамилии не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
    )
    middle_name = models.CharField(
        verbose_name='Отчество',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина отчества не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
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
    # валидатор номера телефона: от 9 до 15 цифр, с опциональным + в начале
    phone_regex = RegexValidator(
        regex=r'^\+?\d{9,15}$',
        message='Номер должен быть в формате: "+999999999". До 15 цифр.',
    )
    phone = models.CharField(
        'Телефон',
        validators=(phone_regex,),
        max_length=16,  # + и до 15 цифр
        unique=True,
        blank=True,
    )
    city = models.CharField(
        verbose_name='Город',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина названия не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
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

    @property
    def is_superuser_or_admin(self):
        """Является ли пользователь суперпользователем или администратором."""
        self.refresh_from_db()
        return self.is_superuser or self.role == Role.ADMIN
