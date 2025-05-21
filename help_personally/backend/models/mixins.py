"""Миксины с общими полями для моделей."""

from django.db import models  # type:ignore
from django.core.validators import MaxLengthValidator  # type:ignore
from phonenumber_field.validators import validate_international_phonenumber

from backend.constants import NAME_MAX_LENGTH
from backend.validators import validate_username


class UserFieldsMixin(models.Model):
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
        blank=True,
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
        blank=True,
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
        validators=(validate_international_phonenumber,),
        max_length=16,  # + и до 15 цифр
        unique=True,
        blank=True,
    )
    email = models.EmailField(
        verbose_name='Емайл',
        unique=True,
        default='default@mail.ru',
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
        abstract = True
