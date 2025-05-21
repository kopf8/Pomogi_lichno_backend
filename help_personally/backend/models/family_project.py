"""Модель проекта сбора средств для семьи."""

from django.db import models  # type:ignore
from django.core.validators import MinValueValidator  # type: ignore
from django.core.validators import (
    MaxLengthValidator,  # type:ignore
)
from mdeditor.fields import MDTextField

from .family_card import FamilyCard
from backend.constants import (
    MONEY_MAX_DIGITS,
    MONEY_DECIMAL_DIGITS,
    SHORT_TEXT_MAX_LENGTH,
)
from backend.validators import validate_username


class FamilyProject(models.Model):
    """Модель проекта сбора средств."""

    family = models.ForeignKey(
        FamilyCard,
        related_name='projects',
        on_delete=models.CASCADE,
    )
    total_amount = models.DecimalField(
        max_digits=MONEY_MAX_DIGITS,
        decimal_places=MONEY_DECIMAL_DIGITS,
        validators=(MinValueValidator(0),),
    )
    current_amount = models.DecimalField(
        max_digits=MONEY_MAX_DIGITS,
        decimal_places=MONEY_DECIMAL_DIGITS,
        validators=(MinValueValidator(0),),
    )
    # Нужна помощь: многодетная мама в тяжёлой жизненной ситуации
    header = models.CharField(
        verbose_name='Заголовок',
        max_length=SHORT_TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                SHORT_TEXT_MAX_LENGTH,
                f'Длина не может быть больше {SHORT_TEXT_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
    description = MDTextField(
        verbose_name='Описание (Markdown)',
        blank=True,
    )
    created_at = models.DateTimeField(
        verbose_name='Дата создания проекта',
        auto_now_add=True,
        db_index=True,
    )
    updated_at = models.DateTimeField(auto_now=True)
    is_closed = models.BooleanField(
        default=False,
        verbose_name='Закрыто',
        help_text='Завершённый проект закрывается.',
    )
    is_successful = models.BooleanField(
        default=False,
        verbose_name='Успешно',
        help_text='Удалось ли собрать требуемую сумму.',
    )

    class Meta:
        verbose_name = 'Проект сбора средств'
        verbose_name_plural = 'Проекты сбора средств'

    def __str__(self):
        """Строковое представление."""
        return f'Проект сбора средств с id {self.id}'
