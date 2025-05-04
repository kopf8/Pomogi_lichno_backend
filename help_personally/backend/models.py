"""Модели приложения."""

from django.db import models  # type:ignore
from django.contrib.auth.models import AbstractUser  # type:ignore
from django.core.validators import (MaxLengthValidator,  # type:ignore
                                    RegexValidator)

from .validators import (validate_username, validate_email,
                         MaxLengthPasswordValidator)
from .constants import NAME_MAX_LENGTH, EMAIL_MAX_LENGTH, PASSWORD_MAX_LENGTH


class Role(models.TextChoices):
    """Роли пользователя."""

    USER = "user", "Пользователь"
    ADMIN = "admin", "Администратор"
    MODERATOR = "moderator", "Модератор"


def get_role_max_length():
    """Длина поля роли."""
    return max(len(role[0]) for role in Role.choices)


class CustomUser(AbstractUser):
    """Модель пользователя."""

    username = models.CharField(
        verbose_name='Логин',
        max_length=NAME_MAX_LENGTH,
        validators=(MaxLengthValidator,
                    validate_username),
        unique=True,
        blank=True,
    )
    password = models.CharField(
        max_length=PASSWORD_MAX_LENGTH,
        validators=(MaxLengthValidator,
                    MaxLengthPasswordValidator),
        verbose_name='Пароль',
        blank=True,
    )
    email = models.EmailField(
        verbose_name='Емайл',
        max_length=EMAIL_MAX_LENGTH,
        validators=(MaxLengthValidator,
                    validate_email),
        unique=True,
    )
    first_name = models.CharField(
        verbose_name='Имя пользователя',
        max_length=NAME_MAX_LENGTH,
        validators=(MaxLengthValidator,
                    validate_username),
    )
    last_name = models.CharField(
        verbose_name='Фамилия',
        max_length=NAME_MAX_LENGTH,
        validators=(MaxLengthValidator,
                    validate_username),
    )
    middle_name = models.CharField(
        verbose_name='Отчество',
        max_length=NAME_MAX_LENGTH,
        validators=(MaxLengthValidator,
                    validate_username),
    )
    role = models.CharField(
        verbose_name='Роль',
        choices=Role.choices,
        max_length=get_role_max_length(),
        validators=(MaxLengthValidator,),
        default=Role.USER,
    )
    # валидатор номера телефона: от 9 до 15 цифр, с опциональным + в начале
    phone_regex = RegexValidator(
        regex=r'^\+?\d{9,15}$',
        message="Номер должен быть в формате: '+999999999'. До 15 цифр."
    )
    phone = models.CharField(
        'Телефон',
        validators=(phone_regex,),
        max_length=16,   # + и до 15 цифр
        unique=True,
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
