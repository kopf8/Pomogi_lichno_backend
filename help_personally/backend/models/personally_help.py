from django.core.validators import MaxLengthValidator
from django.db import models

from .family_card import FamilyCard
from .mixins.user_fields import UserFieldsMixin
from .mixins.confidential_policy import ConfidentialPolicyMixin
from .mixins.created_updated import CreatedUpdatedMixin
from backend.constants import LimitTextFieldConst
from backend.validators import validate_situation


class HelpPersonally(UserFieldsMixin, CreatedUpdatedMixin, ConfidentialPolicyMixin):
    """Модель для персональной помощи семьям."""

    family = models.ForeignKey(
        FamilyCard,
        on_delete=models.CASCADE,
        related_name='personally_request',
        verbose_name='Семья',
        help_text='Какой семье хотите помочь?',
    )
    description_help = models.TextField(
        'Описание помощи',
        help_text='Расскажите, почему и как бы вы хотели помочь',
        validators=(
            MaxLengthValidator(
                LimitTextFieldConst.DESC_HELP_FIELD,
                f'Длина описания не может быть больше '
                f'{LimitTextFieldConst.DESC_HELP_FIELD} символов.',
            ),
            validate_situation,
        ),
    )

    class Meta:
        verbose_name = 'Заявка от желающего помочь лично'
        verbose_name_plural = 'Заявки от желающих помочь лично'

    def __str__(self):
        return self.family.family_name
