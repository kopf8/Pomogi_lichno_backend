import uuid
from django.db import models
from backend.models import FamilyRequest
from backend.models.mixins import CreatedUpdatedMixin


class Status(models.TextChoices):
    PENDING = 'pending', 'pending'
    CANCELED = 'canceled', 'canceled'
    SUCCEEDED = 'succeeded', 'succeeded'


def get_status_max_length():
    """Длина поля статуса."""
    return max(len(status[0]) for status in Status.choices)


class Currency(models.TextChoices):
    RUB = 'RUB', '₽'


def get_currency_max_length():
    """Длина поля статуса."""
    return max(len(currency[0]) for currency in Currency.choices)


class Donation(
    CreatedUpdatedMixin,
):
    """Модель для вэбхука уведомления о донате пользователя."""

    yookassa_payment_id = models.CharField(
        'ID доната в юкассе',
        max_length=128,
        blank=False,
        null=False,
        unique=True,
        default=uuid.uuid4,
    )
    yookassa_created_at = models.DateTimeField(
        'Дата создания в юкассе',
        blank=False,
        null=False,
    )
    value = models.DecimalField(
        'Сумма',
        max_digits=10,
        decimal_places=2,
        blank=False,
        null=False,
    )
    currency = models.CharField(
        'Валюта',
        max_length=get_currency_max_length(),
        choices=Currency.choices,
        default=Currency.RUB,
        blank=False,
        null=False,
    )
    status = models.CharField(
        'Статус',
        max_length=get_status_max_length(),
        choices=Status.choices,
        blank=False,
        null=False,
    )
    description = models.CharField('Описание', max_length=255)
    offline = models.BooleanField('Офлайн', default=False)
    family_request = models.ManyToManyField(
        FamilyRequest,
        blank=True,
        verbose_name=FamilyRequest._meta.verbose_name,
        related_name='donation',
    )
    first_name = models.CharField(
        'Благотворитель',
        max_length=100,
        default='Анонимно',
        blank=True,
        null=True,
    )
    payment_method = models.CharField(
        'Метод платежа',
        max_length=100,
        default='Сведения отсутствуют',
    )

    class Meta:
        verbose_name = 'Пожертвование'
        verbose_name_plural = 'Пожертвования'

    def __str__(self):
        return (
            f'Донат {self.value}₽ от <{self.yookassa_created_at:%d.%m.%Y %H:%M}> '
            f'на: {
                self.family_request.first()
                if self.family_request.first()
                else "<Не указано>"
            }'
        )
