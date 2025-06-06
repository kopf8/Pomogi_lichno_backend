from django.db import models


class TeamMemberTitle(models.Model):
    """Модель должности, связанной с членами команды."""

    name = models.CharField('Название должности', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Должность'
        verbose_name_plural = 'Должности'

    def __str__(self):
        return self.name
