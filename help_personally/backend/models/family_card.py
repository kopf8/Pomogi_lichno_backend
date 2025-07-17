"""Модель карточки семьи."""

from django.db import models
from django.core.validators import (
    MaxLengthValidator,
)
from mdeditor.fields import MDTextField

from backend.validators import validate_family_name
from backend.constants import (
    LimitTextFieldConst,
    FAMILY_HISTORY_MAX_LENGTH,
)
from backend.models.mixins import CreatedUpdatedMixin


class FamilyCard(CreatedUpdatedMixin):
    """Модель карточки семьи."""

    is_closed = models.BooleanField(
        default=False,
        verbose_name='Закрыто',
        help_text='Ненужная больше карточка закрывается.',
    )
    # Семья Натальи Калининой
    family_name = models.CharField(
        verbose_name='Фамилия семьи',
        max_length=LimitTextFieldConst.SHORT_TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                LimitTextFieldConst.SHORT_TEXT_MAX_LENGTH,
                f'Длина фамилии не может быть больше '
                f'{LimitTextFieldConst.SHORT_TEXT_MAX_LENGTH} символов.',
            ),
            validate_family_name,
        ),
        blank=True,
    )

    history = MDTextField(
        verbose_name='История семьи (Markdown)',
        blank=True,
        max_length=FAMILY_HISTORY_MAX_LENGTH,
    )

    class Meta:
        verbose_name = 'Семья – карточка'
        verbose_name_plural = 'Семьи - карточки'
        ordering = ('family_name',)

    def __str__(self):
        """Строковое представление."""
        return self.family_name
