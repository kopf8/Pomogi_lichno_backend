from django.db import models


class Reports(models.Model):
    """Модель отчётов."""

    year = models.CharField('Год', max_length=4)
    pdf_file = models.FileField('PDF', upload_to='reports/')

    class Meta:
        ordering = ('-year',)
        verbose_name = 'Отчет'
        verbose_name_plural = 'Отчеты'

    def __str__(self):
        return f'Отчёты за {self.year} год'


class Requisites(models.Model):
    """Модель реквизитов."""

    name = models.CharField('Организация', max_length=100)
    inn = models.CharField('ИНН', max_length=12, unique=True)
    kpp = models.CharField('КПП', max_length=9)
    ogrn = models.CharField('ОГРН/ОГРНИП', max_length=15)
    current_account = models.CharField('Расчётный счёт', max_length=20)
    bik = models.CharField('БИК', max_length=9)
    executive_director = models.CharField('Исполнительный директор', max_length=100)
    email = models.EmailField(
        'Почта',
    )
    correspondent_account = models.CharField('Корреспондентский счёт', max_length=20)
    address = models.TextField(
        'Юридический адрес',
    )

    class Meta:
        verbose_name = 'Реквизиты'
        verbose_name_plural = 'Реквизиты'

    def __str__(self):
        return self.name
