"""Модель для заявки волонтёра."""

from django.db import models  # type:ignore
from django.core.validators import MaxLengthValidator  # type:ignore
from django.conf import settings

from .custom_user import CustomUser
from backend.validators import validate_username
from backend.constants import (
    NAME_MAX_LENGTH,
    TEXT_MAX_LENGTH,
    SHORT_TEXT_MAX_LENGTH,
)


class VolunteerApplication(CustomUser):
    """Модель заявки волонтёра."""

    birth_date = models.DateField('Дата рождения', null=True, blank=True)
    avatar = models.ImageField(
        verbose_name='Аватар',
        upload_to='users/',
        default=settings.DEFAULT_AVATAR,
        blank=True,
    )
    work = models.CharField(
        verbose_name='Род занятий',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина рода занятий не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
    previous_org = models.CharField(
        verbose_name='Предыдущая организация',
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
    experience = models.CharField(
        verbose_name='Предыдущий опыт',
        max_length=TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                TEXT_MAX_LENGTH,
                f'Длина описания не может быть больше {TEXT_MAX_LENGTH}.',
            ),
            validate_username,
        ),
    )
    is_working = models.BooleanField(
        'Активен? - pending/null, True, False',
        default=True,
        null=True,
        help_text='Отмечайте, если пользователь активен',
    )
    application_date = models.DateTimeField(
        verbose_name='Дата подачи заявки', auto_now_add=True, db_index=True
    )
    updated_at = models.DateTimeField(auto_now=True)
    skills = models.CharField(
        verbose_name='Навыки',
        max_length=TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                TEXT_MAX_LENGTH,
                f'Длина описания не может быть больше {TEXT_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
    availability = models.CharField(
        verbose_name='Время доступности',
        max_length=SHORT_TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                SHORT_TEXT_MAX_LENGTH,
                f'Длина времени не может быть больше {SHORT_TEXT_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
