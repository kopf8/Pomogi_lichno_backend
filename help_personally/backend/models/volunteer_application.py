"""Модель для заявки волонтёра."""

from django.db import models
from django.core.validators import MaxLengthValidator
from django.conf import settings
from PIL import UnidentifiedImageError

from backend.validators import (
    validate_username,
    validate_birthday,
    validate_previous_org,
    validate_experience,
)
from backend.constants import (
    NAME_MAX_LENGTH,
    LimitTextFieldConst,
)
from backend.utils_images import process_image
from backend.models.mixins import (
    CreatedUpdatedMixin,
    UserFieldsMixin,
    ConfidentialPolicyMixin,
)


class VolunteerApplication(
    UserFieldsMixin, CreatedUpdatedMixin, ConfidentialPolicyMixin
):
    """Модель заявки волонтёра."""

    birth_date = models.DateField(
        verbose_name='Дата рождения',
        null=False,
        blank=False,
        validators=(validate_birthday,),
    )
    avatar = models.ImageField(
        verbose_name='Фотография',
        upload_to=settings.VOLUNTEER_PHOTOS_FOLDER,
        blank=False,
        null=False,
    )
    work = models.CharField(
        verbose_name='Род занятий',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина рода занятий не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_username,
        ),
        blank=False,
        null=False,
    )
    previous_org = models.CharField(
        verbose_name='Предыдущая организация',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина названия не может быть больше {NAME_MAX_LENGTH} символов.',
            ),
            validate_previous_org,
        ),
        blank=True,
        null=False,
    )
    experience = models.TextField(
        verbose_name='Предыдущий опыт',
        max_length=LimitTextFieldConst.TEXT_MAX_LENGTH,
        blank=True,
        null=False,
        validators=(
            MaxLengthValidator(
                LimitTextFieldConst.TEXT_MAX_LENGTH,
                f'Длина описания не может быть больше '
                f'{LimitTextFieldConst.TEXT_MAX_LENGTH} символов.',
            ),
            validate_experience,
        ),
    )
    is_in_work = models.BooleanField(
        'Заявка в работе? True, False',
        default=True,
        help_text='Отмечайте, если заявка в работе',
    )

    class Meta:
        verbose_name = 'Заявка – волонтёр'
        verbose_name_plural = 'Заявки – волонтёры'
        ordering = ('last_name',)

    def __str__(self):
        """Строковое представление."""
        return f'Заявка волонтёра {self.last_name}'

    def save(self, *args, **kwargs):
        if self.avatar and (not self.pk or 'update_fields' in kwargs):
            try:
                content_file, name = process_image(self.avatar)
                self.avatar.save(name, content_file, save=False)
            except (OSError, UnidentifiedImageError) as err:
                raise ValueError('Фотографию не удалось обработать!') from err
        super().save(*args, **kwargs)
