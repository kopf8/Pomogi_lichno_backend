"""Модель заявки семьи."""

from django.db import models  # type:ignore

from django.core.validators import (
    MaxLengthValidator,  # type:ignore
)

from backend.validators import validate_address
from backend.constants import (
    NAME_MAX_LENGTH,
    TEXT_MAX_LENGTH,
    LONG_TEXT_MAX_LENGTH,
)
from backend.models.mixins import (
    CreatedUpdatedMixin,
    UserFieldsMixin,
    ConfidentialPolicyMixin,
)


class Status(models.TextChoices):
    NEW_IN = 'new', 'Новая заявка'
    IN_PROGRESS = 'in_work', 'В работе'
    HELP_COMPLETED = 'done', 'Обработана'
    REJECTED = 'rejected', 'Отказано'


def get_status_max_length():
    """Длина поля статуса."""
    return max(len(status[0]) for status in Status.choices)


STATUS_MAX_LENGTH = get_status_max_length()


class FamilyApplication(UserFieldsMixin, CreatedUpdatedMixin, ConfidentialPolicyMixin):
    """Модель заявки семьи."""

    district = models.CharField(
        verbose_name='Район',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина названия не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_address,
        ),
        blank=True,
    )
    address = models.CharField(
        verbose_name='Адрес',
        max_length=TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                TEXT_MAX_LENGTH,
                f'Длина адреса не может быть больше {TEXT_MAX_LENGTH}.',
            ),
            validate_address,
        ),
        blank=True,
    )
    situation = models.CharField(
        verbose_name='Ситуация',
        max_length=LONG_TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                TEXT_MAX_LENGTH,
                f'Длина описания не может быть больше {TEXT_MAX_LENGTH}.',
            ),
        ),
        blank=True,
    )
    status = models.CharField(
        verbose_name='Статус',
        max_length=STATUS_MAX_LENGTH,
        choices=Status.choices,
        default=Status.NEW_IN,
    )

    class Meta:
        verbose_name = 'Семья – заявка'
        verbose_name_plural = 'Семья – заявки'

    def __str__(self):
        """Строковое представление."""
        return f'Заявка {self.last_name} от {self.created_at}'
