"""Миксин с полями пользователей."""

from django.db import models
from django.core.validators import MaxLengthValidator
from phonenumber_field.validators import validate_international_phonenumber

from backend.constants import NAME_MAX_LENGTH
from backend.validators import validate_username, validate_gap_in_value


class UserFieldsMixin(models.Model):
    first_name = models.CharField(
        verbose_name='Имя',
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина имени не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_username,
        ),
    )
    last_name = models.CharField(
        verbose_name='Фамилия',
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина фамилии не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_username,
        ),
    )
    middle_name = models.CharField(
        verbose_name='Отчество',
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина отчества не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_username,
        ),
    )
    phone = models.CharField(
        'Телефон',
        validators=(validate_international_phonenumber, validate_gap_in_value),
        unique=True,
        null=False,
        blank=False,
        help_text='Формат ввода номера: <+79104366339>',
        error_messages={'unique': 'Такой телефон уже существует.'},
    )
    email = models.EmailField(
        verbose_name='Емайл',
        unique=True,
        blank=False,
        null=False,
        help_text='Формат ввода email: <user@maildomain.org>',
        error_messages={'unique': 'Такой емайл уже существует.'},
    )
    city = models.CharField(
        verbose_name='Город',
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина названия не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_username,
        ),
    )

    class Meta:
        abstract = True
