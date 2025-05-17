from django.db import models

from backend.constants import YEARS_MAX_LENGTH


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
