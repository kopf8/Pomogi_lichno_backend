from mdeditor.fields import MDTextField
from django.db import models
from backend.constants import QuestionBlockConstants


class QuestionBlock(models.Model):
    """Модель для блока с вопросом и описанием.

    Используется для отображения заголовка и markdown-контента
    в разделе 'У вас есть вопросы?' или аналогичных информационных блоках.
    Атрибуты:
        label: str - Заголовок блока.
        content: str - Контент блока в формате Markdown.
    """

    label = models.CharField(
        'Заголовок', max_length=QuestionBlockConstants.MAX_LENGTH_LABEL
    )
    content = MDTextField('Контент (markdown)')

    class Meta:
        verbose_name = 'Блок вопросов'
        verbose_name_plural = 'Блоки вопросов'

    def __str__(self):
        return self.label
