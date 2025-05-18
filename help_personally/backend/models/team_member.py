from django.db import models
from django.conf import settings

from backend.constants import (
    TeamMemberConstants,
)


class TeamMember(models.Model):
    name = models.CharField('Имя', max_length=TeamMemberConstants.MAX_LENGTH_NAME,)
    position = models.CharField(
        'Должность', max_length=TeamMemberConstants.MAX_LENGTH_POSITION,
    )
    photo = models.ImageField('Фотография', upload_to=settings.TEAM_MEMBER_FOLDER,)

    class Meta:
        verbose_name = 'Член команды'
        verbose_name_plural = 'Наша команда'

    def __str__(self):
        return self.name
