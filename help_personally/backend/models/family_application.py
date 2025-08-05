"""Модель заявки семьи."""

from django.db import models

from django.core.validators import (
    MaxLengthValidator,
)

from backend.validators import (
    validate_address,
    validate_district,
    validate_situation,
)

from backend.constants import (
    NAME_MAX_LENGTH,
    LimitTextFieldConst,
)
from backend.models.mixins import (
    CreatedUpdatedMixin,
    UserFieldsMixin,
    ConfidentialPolicyMixin,
)


class Status(models.TextChoices):
    NEW_IN = 'new_in', 'Получено'
    COMPLETED = 'completed', 'Выполнено'


def get_status_max_length():
    """Длина поля статуса."""
    return max(len(status[0]) for status in Status.choices)


STATUS_MAX_LENGTH = get_status_max_length()


class FamilyApplication(UserFieldsMixin, CreatedUpdatedMixin, ConfidentialPolicyMixin):
    """Модель заявки семьи."""

    district = models.CharField(
        verbose_name='Район',
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина названия не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_district,
        ),
    )
    address = models.CharField(
        verbose_name='Адрес',
        validators=(
            MaxLengthValidator(
                LimitTextFieldConst.TEXT_MAX_LENGTH,
                f'Длина адреса не может быть больше '
                f'{LimitTextFieldConst.TEXT_MAX_LENGTH} символов.',
            ),
            validate_address,
        ),
    )
    situation = models.TextField(
        verbose_name='Ситуация',
        validators=(
            MaxLengthValidator(
                LimitTextFieldConst.LONG_TEXT_MAX_LENGTH,
                f'Длина описания не может быть больше '
                f'{LimitTextFieldConst.LONG_TEXT_MAX_LENGTH} символов.',
            ),
            validate_situation,
        ),
    )
    status = models.CharField(
        verbose_name='Статус',
        max_length=STATUS_MAX_LENGTH,
        choices=Status.choices,
        default=Status.NEW_IN,
    )

    class Meta:
        verbose_name = 'Заявка от семьи на помощь'
        verbose_name_plural = 'Заявки от семей на помощь'

    def __str__(self):
        """Строковое представление."""
        return f'Заявка {self.last_name} от {self.created_at}'
