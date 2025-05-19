from django.db import models

from backend.constants import FREQUENT_QUESTION_MAX_LENGTH


class FrequentQuestion(models.Model):
    """Часто задаваемые вопросы."""

    question = models.CharField('Вопрос', max_length=FREQUENT_QUESTION_MAX_LENGTH)
    answer = models.TextField('Ответ')

    class Meta:
        verbose_name = 'Часто задаваемый вопрос'
        verbose_name_plural = 'Часто задаваемые вопросы'

    def __str__(self):
        return self.question
