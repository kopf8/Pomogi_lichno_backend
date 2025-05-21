"""Модель для документов семьи."""

from django.db import models  # type:ignore
from django.conf import settings

from .family_card import FamilyCard


class FamilyDocument(models.Model):
    """Документы семьи."""

    family = models.ForeignKey(
        FamilyCard,
        related_name='documents',
        on_delete=models.CASCADE,
    )
    document = models.ImageField(
        upload_to=settings.FAMILY_DOCUMENTS_FOLDER,
    )

    class Meta:
        unique_together = ('family', 'document')
        verbose_name = 'Документ семьи'
        verbose_name_plural = 'Документы семьи'

    def __str__(self):
        """Строковое представление."""
        return f'Документ семьи с id {self.id}'
