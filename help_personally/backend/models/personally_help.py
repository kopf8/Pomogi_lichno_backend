from django.db import models

from .family_card import FamilyCard
from .mixins.user_fields import UserFieldsMixin
from .mixins.confidential_policy import ConfidentialPolicyMixin
from .mixins.created_updated import CreatedUpdatedMixin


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
        'Описание помощи', help_text='Расскажите, почему и как бы вы хотели помочь'
    )

    class Meta:
        verbose_name = 'Помочь лично'
        verbose_name_plural = 'Помочь - лично'

    def __str__(self):
        return self.family
