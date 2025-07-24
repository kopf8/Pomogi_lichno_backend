from django.db import models

from backend.constants import (
    FREQUENT_QUESTION_MAX_LENGTH,
    FAQ_SLUG_MAX_LENGTH,
)


class FrequentQuestion(models.Model):
    """Часто задаваемые вопросы."""

    class FaqType(models.TextChoices):
        HELP = 'help', 'Помощь'
        VOLUNTEER = 'volunteer', 'Волонтёрам'

    question = models.CharField('Вопрос', max_length=FREQUENT_QUESTION_MAX_LENGTH)
    answer = models.TextField('Ответ')
    slug = models.CharField(
        'Тип вопроса',
        max_length=FAQ_SLUG_MAX_LENGTH,
        choices=FaqType.choices,
        default=FaqType.HELP,
    )

    class Meta:
        verbose_name = 'Часто задаваемый вопрос'
        verbose_name_plural = 'Часто задаваемые вопросы'

    def __str__(self):
        return self.question
