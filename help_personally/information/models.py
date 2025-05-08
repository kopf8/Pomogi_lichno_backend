from django.db import models

from help_personally.backend.constants import (
    KPP_BIK_MAX_LENGTH,
    MAX_LENGTH,
    ACCOUNT_MAX_LENGTH,
    INN_MAX_LENGTH,
    OGRN_MAX_LENGTH,
    YEARS_MAX_LENGTH
)

class Reports(models.Model):
    """Модель отчётов."""

    year = models.CharField('Год', max_length=YEARS_MAX_LENGTH)
    pdf_file = models.FileField('PDF', upload_to='reports/')

    class Meta:
        ordering = ('-year',)
        verbose_name = 'Отчет'
        verbose_name_plural = 'Отчеты'

    def __str__(self):
        return f'Отчёты за {self.year} год'


class Requisites(models.Model):
    """Модель реквизитов."""

    name = models.CharField('Организация', max_length=MAX_LENGTH)
    inn = models.CharField('ИНН', max_length=INN_MAX_LENGTH, unique=True)
    kpp = models.CharField('КПП', max_length=KPP_BIK_MAX_LENGTH)
    ogrn = models.CharField('ОГРН/ОГРНИП', max_length=OGRN_MAX_LENGTH)
    current_account = models.CharField('Расчётный счёт', max_length=ACCOUNT_MAX_LENGTH)
    bik = models.CharField('БИК', max_length=KPP_BIK_MAX_LENGTH)
    executive_director = models.CharField('Исполнительный директор', max_length=MAX_LENGTH)
    email = models.EmailField(
        'Почта',
    )
    correspondent_account = models.CharField('Корреспондентский счёт', max_length=ACCOUNT_MAX_LENGTH)
    address = models.TextField(
        'Юридический адрес',
    )

    class Meta:
        verbose_name = 'Реквизиты'
        verbose_name_plural = 'Реквизиты'

    def __str__(self):
        return self.name
