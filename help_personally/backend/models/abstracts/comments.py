from django.db import models
from django.core.validators import MaxLengthValidator
from backend.models.mixins import (
    CreatedUpdatedMixin,
    ConfidentialPolicyMixin,
)
from backend.validators import validate_situation, validate_username
from backend.constants import LimitTextFieldConst, NAME_MAX_LENGTH


class AbstractComment(CreatedUpdatedMixin, ConfidentialPolicyMixin):
    """
    Абстрактная модель комментариев.
    """

    name = models.TextField(
        verbose_name='Имя',
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина имени не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_username,
        ),
    )
    email = models.EmailField(verbose_name='Электронная почта')
    text = models.TextField(
        verbose_name='Текст комментария',
        validators=(
            MaxLengthValidator(
                LimitTextFieldConst.TEXT_MAX_LENGTH,
                f'Длина комментария не может быть больше '
                f'{LimitTextFieldConst.TEXT_MAX_LENGTH} символов.',
            ),
            validate_situation,
        ),
    )

    class Meta:
        abstract = True
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

    def __str__(self):
        return f'{self.name}: {self.text[:50]}'
