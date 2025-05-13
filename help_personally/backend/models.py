"""Модели приложения."""

from django.db import models  # type:ignore
from django.contrib.auth.models import AbstractUser  # type:ignore
from django.core.validators import (
    MaxLengthValidator,  # type:ignore
    RegexValidator,
)
from django.conf import settings
from mdeditor.fields import MDTextField

from .validators import validate_username, validate_email, MaxLengthPasswordValidator
from .constants import (
    NAME_MAX_LENGTH,
    EMAIL_MAX_LENGTH,
    PASSWORD_MAX_LENGTH,
    TEXT_MAX_LENGTH,
    SHORT_TEXT_MAX_LENGTH,
)


class Role(models.TextChoices):
    """Роли пользователя."""

    USER = 'user', 'Пользователь'
    ADMIN = 'admin', 'Администратор'
    MODERATOR = 'moderator', 'Модератор'


def get_role_max_length():
    """Длина поля роли."""
    return max(len(role[0]) for role in Role.choices)


ROLE_MAX_LENGTH = get_role_max_length()


class CustomUser(AbstractUser):
    """Модель пользователя."""

    username = models.CharField(
        verbose_name='Логин',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH, f'Длина логина не может быть больше {NAME_MAX_LENGTH}.'
            ),
            validate_username,
        ),
        unique=True,
        blank=True,
    )
    password = models.CharField(
        max_length=PASSWORD_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                PASSWORD_MAX_LENGTH,
                f'Длина пароля не может быть больше {PASSWORD_MAX_LENGTH}.',
            ),
            MaxLengthPasswordValidator,
        ),
        verbose_name='Пароль',
        blank=True,
    )
    email = models.EmailField(
        verbose_name='Емайл',
        max_length=EMAIL_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                EMAIL_MAX_LENGTH,
                f'Длина емайла не может быть больше {EMAIL_MAX_LENGTH}.',
            ),
            validate_email,
        ),
        unique=True,
    )
    first_name = models.CharField(
        verbose_name='Имя пользователя',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH, f'Длина имени не может быть больше {NAME_MAX_LENGTH}.'
            ),
            validate_username,
        ),
    )
    last_name = models.CharField(
        verbose_name='Фамилия',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина фамилии не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
    )
    middle_name = models.CharField(
        verbose_name='Отчество',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина отчества не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
    role = models.CharField(
        verbose_name='Роль',
        choices=Role.choices,
        max_length=ROLE_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                ROLE_MAX_LENGTH, f'Длина роли не может быть больше {ROLE_MAX_LENGTH}.'
            ),
        ),
        default=Role.USER,
    )
    # валидатор номера телефона: от 9 до 15 цифр, с опциональным + в начале
    phone_regex = RegexValidator(
        regex=r'^\+?\d{9,15}$',
        message='Номер должен быть в формате: "+999999999". До 15 цифр.',
    )
    phone = models.CharField(
        'Телефон',
        validators=(phone_regex,),
        max_length=16,  # + и до 15 цифр
        unique=True,
        blank=True,
    )
    city = models.CharField(
        verbose_name='Город',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина названия города не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )

    class Meta:
        """Настройки."""

        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        ordering = ('username',)

    def __str__(self):
        """Строковое представление."""
        return self.username

    @property
    def is_superuser_or_admin(self):
        """Является ли пользователь суперпользователем или администратором."""
        self.refresh_from_db()
        return self.is_superuser or self.role == Role.ADMIN


class Volunteer(CustomUser):
    """Модель волонтёра."""

    birth_date = models.DateField('Дата рождения', null=True, blank=True)
    avatar = models.ImageField(
        verbose_name='Аватар',
        upload_to='users/',
        default=settings.DEFAULT_AVATAR,
        blank=True,
    )
    work = models.CharField(
        verbose_name='Род занятий',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина рода занятий не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
    previous_org = models.CharField(
        verbose_name='Предыдущая организация',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина названия не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
    experience = models.CharField(
        verbose_name='Предыдущий опыт',
        max_length=TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                TEXT_MAX_LENGTH,
                f'Длина описания не может быть больше {TEXT_MAX_LENGTH}.',
            ),
            validate_username,
        ),
    )
    is_working = models.BooleanField(
        'Активен? - pending/null, True, False',
        default=True,
        null=True,
        help_text='Отмечайте, если пользователь активен',
    )
    application_date = models.DateTimeField(
        verbose_name='Дата подачи заявки', auto_now_add=True, db_index=True
    )
    skills = models.CharField(
        verbose_name='Навыки',
        max_length=TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                TEXT_MAX_LENGTH,
                f'Длина описания не может быть больше {TEXT_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
    availability = models.CharField(
        verbose_name='Время доступности',
        max_length=SHORT_TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                SHORT_TEXT_MAX_LENGTH,
                f'Длина времени не может быть больше {SHORT_TEXT_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )


class Family(models.Model):
    """Модель семьи."""

    class Status(models.TextChoices):
        # В status указывается вручную максимальная длина статуса
        NEW_IN = 'new', 'Новая заявка'
        IN_PROGRESS = 'in_work', 'В работе'
        HELP_COMPLETED = 'done', 'Выполнено'
        REJECTED = 'rejected', 'Отказано'

    family_name = models.CharField(
        verbose_name='Фамилия семьи',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина фамилии семьи не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
    district = models.CharField(
        verbose_name='Район',
        max_length=NAME_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                NAME_MAX_LENGTH,
                f'Длина названия района не может быть больше {NAME_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
    address = models.CharField(
        verbose_name='Адрес',
        max_length=TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                TEXT_MAX_LENGTH, f'Длина адреса не может быть больше {TEXT_MAX_LENGTH}.'
            ),
            validate_username,
        ),
        blank=True,
    )
    situation = models.CharField(
        verbose_name='Ситуация',
        max_length=TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                TEXT_MAX_LENGTH,
                f'Длина описания ситуации не может быть больше {TEXT_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
    children_count = models.SmallIntegerField(
        verbose_name='Число детей',
    )
    contact_persons = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name='families_contacts',
        verbose_name='Контактные лица',
    )
    needs = models.CharField(
        verbose_name='Нужды',
        max_length=TEXT_MAX_LENGTH,
        validators=(
            MaxLengthValidator(
                TEXT_MAX_LENGTH,
                f'Длина описания нужд не может быть больше {TEXT_MAX_LENGTH}.',
            ),
            validate_username,
        ),
        blank=True,
    )
    status = models.CharField(
        max_length=14,
        choices=Status.choices,
        default=Status.NEW_IN,
    )
    registration_date = models.DateTimeField(
        verbose_name='Дата подачи заявки', auto_now_add=True, db_index=True
    )
    helped_by = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        blank=True,
        related_name='families',
        verbose_name='Помогающие лица',
    )
    description = MDTextField(
        verbose_name='Описание (Markdown)',
        blank=True,
    )


class FamilyImage(models.Model):
    """Изображения семьи."""

    family = models.ForeignKey(
        Family,
        related_name='images',
        on_delete=models.CASCADE,
    )
    image = models.ImageField(
        upload_to='family/',
    )
    order = models.PositiveBigIntegerField(
        default=0,
        help_text='Позиция изображения в списке',
    )

    class Meta:
        ordering = ('order',)
        unique_together = ('family', 'image')
