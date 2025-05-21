"""Модель карточки семьи."""

from django.db import models  # type:ignore
from django.core.validators import (
    MaxLengthValidator,  # type:ignore
)
from mdeditor.fields import MDTextField

from backend.validators import validate_username
from backend.constants import (
    SHORT_TEXT_MAX_LENGTH,
    FAMILY_HISTORY_MAX_LENGTH,
    FAMILY_NEWS_MAX_LENGTH,
)


class FamilyCard(models.Model):
    """Модель карточки семьи."""

    created_at = models.DateTimeField(
        verbose_name='Дата создания карточки', auto_now_add=True, db_index=True
    )
    updated_at = models.DateTimeField(
        verbose_name='Дата изменения карточки', auto_now=True
    )
    is_closed = models.BooleanField(
        default=False,
        verbose_name='Закрыто',
        help_text='Ненужная больше карточка закрывается.',
    )
    # Семья Натальи Калининой
    family_name = models.CharField(
        verbose_name='Фамилия семьи',
        max_length=SHORT_TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                SHORT_TEXT_MAX_LENGTH,
                f'Длина фамилии не может быть больше {SHORT_TEXT_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )

    history = MDTextField(
        verbose_name='История семьи (Markdown)',
        blank=True,
        max_length=FAMILY_HISTORY_MAX_LENGTH,
    )
    # Крылова Лиза новости
    news = MDTextField(
        verbose_name='Новости (Markdown)',
        blank=True,
        max_length=FAMILY_NEWS_MAX_LENGTH,
    )


    class Meta:
        verbose_name = 'Карточка семьи'
        verbose_name_plural = 'Карточки семей'
        ordering = ('family_name',)

    def __str__(self):
        """Строковое представление."""
        return self.family_name
