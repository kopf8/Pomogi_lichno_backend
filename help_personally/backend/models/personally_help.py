from django.db import models

from .family_card import FamilyCard
from .mixins.user_fields import UserFieldsMixin
from .mixins.confidential_policy import ConfidentialPolicyMixin
from .mixins.created_updated import CreatedUpdatedMixin
from backend.constants import DESCRIPTION_HELP_FIELD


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
        max_length=DESCRIPTION_HELP_FIELD,
    )

    class Meta:
        verbose_name = 'Помочь лично'
        verbose_name_plural = 'Помочь - лично'

    def __str__(self):
        return self.family.family_name
