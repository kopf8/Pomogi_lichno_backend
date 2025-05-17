from django.core.validators import FileExtensionValidator
from django.db import models
from django.utils import timezone

from ..constants import YEARS_MAX_LENGTH
from ..validators import validate_pdf_size


class Reports(models.Model):
    """Модель отчётов."""

    year = models.CharField('Год', max_length=YEARS_MAX_LENGTH)
    pdf_file = models.FileField(
        'PDF файл',
        upload_to='reports/',
        validators=[FileExtensionValidator(['pdf']), validate_pdf_size],
        help_text='Загрузите PDF файл с годовым отчётом',
    )
    uploaded_at = models.DateTimeField('Дата загрузки', default=timezone.now)
    file_size = models.PositiveIntegerField(
        'Размер файла (байт)', editable=False, null=True
    )

    def save(self, *args, **kwargs):
        if self.pdf_file:
            self.file_size = self.pdf_file.size
        super().save(*args, **kwargs)

    class Meta:
        ordering = ('-year',)
        verbose_name = 'Отчет'
        verbose_name_plural = 'Отчеты'

    def __str__(self):
        return f'Отчёты за {self.year} год'
