from django.db import models

from backend.constants import (
    KPP_BIK_MAX_LENGTH,
    MAX_LENGTH,
    ACCOUNT_MAX_LENGTH,
    INN_MAX_LENGTH,
    OGRN_MAX_LENGTH,
    BANK_MAX_LENGTH,
)


class Requisites(models.Model):
    """Модель реквизитов."""

    name = models.CharField('Организация', max_length=MAX_LENGTH)
    inn = models.CharField('ИНН', max_length=INN_MAX_LENGTH, unique=True)
    kpp = models.CharField('КПП', max_length=KPP_BIK_MAX_LENGTH)
    ogrn = models.CharField('ОГРН/ОГРНИП', max_length=OGRN_MAX_LENGTH)
    current_account = models.CharField('Расчётный счёт', max_length=ACCOUNT_MAX_LENGTH)
    bik = models.CharField('БИК', max_length=KPP_BIK_MAX_LENGTH)
    bank = models.CharField('Банк', max_length=BANK_MAX_LENGTH, null=True)
    executive_director = models.CharField(
        'Директор',
        max_length=MAX_LENGTH,
    )
    email = models.EmailField(
        'Почта',
    )
    correspondent_account = models.CharField(
        'Корреспондентский счёт',
        max_length=ACCOUNT_MAX_LENGTH,
    )
    address = models.TextField(
        'Юридический адрес',
    )

    class Meta:
        verbose_name = 'Реквизиты'
        verbose_name_plural = 'Реквизиты'

    def __str__(self):
        return self.name
