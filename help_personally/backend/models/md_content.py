from django.db import models
from mdeditor.fields import MDTextField
from backend.constants import ContentConstants
from backend.models.mixins import CreatedUpdatedMixin


class MDContent(CreatedUpdatedMixin):
    """
    Модель блоков с MarkDown разметкой
    Вместо числового ID используем строку - понятное имя блока
    """

    title = models.CharField(
        default='',
        max_length=ContentConstants.MAX_LENGTH_TITLE,
        verbose_name='Заголовок',
        help_text='Для отображения заголовка на странице (опционально) \
                   и чтобы отличать блоки в админке',
    )

    slug = models.CharField(
        default='',
        max_length=ContentConstants.MAX_LENGTH_SLUG,
        verbose_name='Техническое название (латиницей)',
        help_text='Без пробелов и спецсимволов - для использования в адресной \
                   строке браузера',
        db_index=True,
    )

    text = MDTextField(
        '',
        max_length=ContentConstants.MAX_LENGTH_TEXT,
        default='',
    )

    class Meta:
        verbose_name = 'Контент'
        verbose_name_plural = 'Контент'

    def __str__(self):
        return f'{self.slug}: {self.text[:50]}'
