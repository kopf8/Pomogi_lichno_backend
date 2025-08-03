from django.db import models
from django.core.validators import MaxLengthValidator

from phonenumber_field.validators import validate_international_phonenumber

from backend.models.mixins import (
    UserFieldsMixin,
    ConfidentialPolicyMixin,
    CreatedUpdatedMixin,
)
from backend.validators import (
    validate_username,
    validate_gap_in_value,
    validate_situation,
)
from backend.constants import NAME_MAX_LENGTH, LimitTextFieldConst


class Question(UserFieldsMixin, ConfidentialPolicyMixin, CreatedUpdatedMixin):
    """
    Модель для хранения вопросов пользователей.
    """

    first_name = models.CharField(
        'Имя',
        blank=False,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина имени не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_username,
        ),
    )
    last_name = models.CharField(
        'Фамилия',
        blank=False,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина фамилии не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_username,
        ),
    )
    phone = models.CharField(
        'Телефон',
        unique=False,
        blank=False,
        validators=(validate_international_phonenumber, validate_gap_in_value),
        help_text='Формат ввода номера: <+79104366339>',
    )
    email = models.EmailField('Email', blank=False, unique=False)
    city = models.CharField(
        'Город',
        blank=False,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина названия не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_username,
        ),
    )

    question = models.TextField(
        verbose_name='Ваш вопрос',
        validators=(
            MaxLengthValidator(
                LimitTextFieldConst.TEXT_MAX_LENGTH,
                f'Длина вопроса не может быть больше '
                f'{LimitTextFieldConst.TEXT_MAX_LENGTH} символов.',
            ),
            validate_situation,
        ),
    )

    class Meta:
        verbose_name = 'Вопрос'
        verbose_name_plural = 'Вопросы'

    def __str__(self):
        return f'{self.first_name} {self.last_name}: {self.question[:50]}'
