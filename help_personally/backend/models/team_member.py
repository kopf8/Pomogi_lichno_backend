from django.conf import settings
from django.db import models
from django.db.models.signals import post_delete
from django.dispatch import receiver

from backend.constants import (
    TeamMemberConstants,
)
from backend.validators import (
    validate_member_name,
)


class TeamMember(models.Model):
    """Модель представления члена команды.

    Содержит имя, должность и фотографию участника.
    """

    name = models.CharField(
        'Имя',
        max_length=TeamMemberConstants.MAX_LENGTH_NAME,
        validators=(validate_member_name,),
    )
    position = models.ForeignKey(
        'Position',
        on_delete=models.PROTECT,
        verbose_name='Должность',
    )
    photo = models.ImageField(
        'Фотография',
        upload_to=settings.TEAM_MEMBER_FOLDER,
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Член команды'
        verbose_name_plural = 'Наша команда'

    def __str__(self):
        return self.name


class Position(models.Model):
    """Модель должности, связанной с членами команды."""

    name = models.CharField('Название должности', max_length=100, unique=True)

    class Meta:
        verbose_name = 'Должность'
        verbose_name_plural = 'Должности'

    def __str__(self):
        return self.name


@receiver(post_delete, sender=TeamMember)
def delete_photo(sender, instance, **kwargs):
    """Обработчик сигнала post_delete для удаления фото из файловой системы.

    Удаляет файл фотографии после удаления объекта TeamMember.
    """
    if instance.photo:
        instance.photo.delete(save=False)
