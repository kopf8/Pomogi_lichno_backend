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
from backend.models.mixins import CreatedUpdatedMixin


class FamilyRequest(CreatedUpdatedMixin):
    """Модель запроса сбора средств."""

    class Status(models.TextChoices):
        NEW = 'new', 'Новый'
        PROCESSING = 'processing', 'В процессе'
        DONE = 'done', 'Выполнен'
        CANCELLED = 'cancelled', 'Отменён'

    family = models.ForeignKey(
        FamilyCard,
        verbose_name=FamilyCard._meta.verbose_name,
        related_name='requests',
        on_delete=models.CASCADE,
    )
    total_amount = models.DecimalField(
        verbose_name='Всего нужно собрать',
        max_digits=MONEY_MAX_DIGITS,
        decimal_places=MONEY_DECIMAL_DIGITS,
        validators=(MinValueValidator(0),),
    )
    current_amount = models.DecimalField(
        verbose_name='Всего собрано',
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
    status = models.CharField(
        max_length=10, choices=Status.choices, default=Status.NEW, verbose_name='Статус'
    )
    publish_request = models.BooleanField(
        default=False,
        verbose_name='Опубликовать сбор средств',
        help_text='Опубликовать сбор средств',
    )
    publish_result = models.BooleanField(
        default=False,
        verbose_name='Опубликовать на странице Кому помогли',
        help_text='Опубликовать на странице Кому помогли',
    )
    # Для страницы Кому помогли
    result_text = MDTextField(
        verbose_name='Текст на странице Кому помогли (Markdown)',
        blank=True,
    )

    class Meta:
        verbose_name = 'Семья - запрос сбора'
        verbose_name_plural = 'Семья - запросы сбора'

    def __str__(self):
        """Строковое представление."""
        return f'Проект сбора средств с id {self.id}'
