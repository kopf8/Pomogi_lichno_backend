from django.db import models
from django.conf import settings

from backend.constants import (
    TeamMemberConstants,
)
from backend.validators import (
    validate_member_name,
)


class TeamMember(models.Model):
    name = models.CharField(
        'Имя', max_length=TeamMemberConstants.MAX_LENGTH_NAME,
        validators=(
            validate_member_name,
        ),
    )
    position = models.ForeignKey('Position', on_delete=models.PROTECT, verbose_name='Должность')
    photo = models.ImageField('Фотография', upload_to=settings.TEAM_MEMBER_FOLDER,)

    class Meta:
        verbose_name = 'Член команды'
        verbose_name_plural = 'Наша команда'

    def __str__(self):
        return self.name


class Position(models.Model):
    name = models.CharField('Название должности', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Должность'
        verbose_name_plural = 'Должности'

    def __str__(self):
        return self.name
