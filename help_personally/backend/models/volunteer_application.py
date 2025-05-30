"""Модель для заявки волонтёра."""

from django.db import models  # type:ignore
from django.core.validators import MaxLengthValidator  # type:ignore
from django.conf import settings

from backend.validators import validate_username
from backend.constants import (
    NAME_MAX_LENGTH,
    TEXT_MAX_LENGTH,
)
from .mixins import UserFieldsMixin


class VolunteerApplication(UserFieldsMixin):
    """Модель заявки волонтёра."""

    birth_date = models.DateField('Дата рождения', null=True, blank=True)
    avatar = models.ImageField(
        verbose_name='Фотография',
        upload_to=settings.VOLUNTEER_PHOTOS_FOLDER,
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
    is_in_work = models.BooleanField(
        'Заявка в работе? True, False',
        default=True,
        help_text='Отмечайте, если заявка в работе',
    )
    application_date = models.DateTimeField(
        verbose_name='Дата подачи заявки', auto_now_add=True, db_index=True
    )
    updated_at = models.DateTimeField(auto_now=True)
    accept_conidential_policy = models.BooleanField(
        default=False,
        verbose_name='Согласие с политикой конфиденциальности',
        help_text='Согласие с политикой конфиденциальности.',
    )

    class Meta:
        verbose_name = 'Заявка волонтёра'
        verbose_name_plural = 'Заявки волонтёров'
        ordering = ('last_name',)

    def __str__(self):
        """Строковое представление."""
        return f'Заявка волонтёра {self.last_name}'
