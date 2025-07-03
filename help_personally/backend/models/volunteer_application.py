"""Модель для заявки волонтёра."""

from datetime import datetime
from django.db import models
from django.core.validators import MaxLengthValidator
from django.conf import settings

from backend.validators import validate_username, validate_birthday
from backend.constants import (
    NAME_MAX_LENGTH,
    TEXT_MAX_LENGTH,
)
from backend.models.mixins import (
    CreatedUpdatedMixin,
    UserFieldsMixin,
    ConfidentialPolicyMixin,
)


class VolunteerApplication(
    UserFieldsMixin, CreatedUpdatedMixin, ConfidentialPolicyMixin
):
    """Модель заявки волонтёра."""

    birth_date = models.DateField(
        verbose_name='Дата рождения',
        null=False,
        blank=False,
        default=datetime.now,
        validators=(validate_birthday,),
    )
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
        blank=False,
        null=False,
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
        blank=False,
        null=False,
    )
    experience = models.TextField(
        verbose_name='Предыдущий опыт',
        max_length=TEXT_MAX_LENGTH,
        blank=False,
        null=False,
        validators=(
            MaxLengthValidator(
                TEXT_MAX_LENGTH,
                f'Длина описания не может быть больше {TEXT_MAX_LENGTH}.',
            ),
        ),
    )
    is_in_work = models.BooleanField(
        'Заявка в работе? True, False',
        default=True,
        help_text='Отмечайте, если заявка в работе',
    )

    class Meta:
        verbose_name = 'Заявка волонтёра'
        verbose_name_plural = 'Заявки волонтёров'
        ordering = ('last_name',)

    def __str__(self):
        """Строковое представление."""
        return f'Заявка волонтёра {self.last_name}'
