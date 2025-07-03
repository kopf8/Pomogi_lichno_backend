"""Миксин с полями пользователей."""

from django.db import models
from django.core.validators import MaxLengthValidator
from phonenumber_field.validators import validate_international_phonenumber

from backend.constants import NAME_MAX_LENGTH
from backend.validators import validate_username, validate_gap_in_value


class UserFieldsMixin(models.Model):
    first_name = models.CharField(
        verbose_name='Имя',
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
    phone = models.CharField(
        'Телефон',
        validators=(validate_international_phonenumber, validate_gap_in_value),
        max_length=16,  # + и до 15 цифр
        unique=True,
        null=False,
        blank=False,
        help_text='Формат ввода номера: <+79104366339>',
    )
    email = models.EmailField(
        verbose_name='Емайл',
        unique=True,
        blank=False,
        null=False,
        help_text='Формат ввода email: <user@maildomain.org>',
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
    )

    class Meta:
        abstract = True
