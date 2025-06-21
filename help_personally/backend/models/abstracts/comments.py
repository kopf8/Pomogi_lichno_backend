from django.db import models
from backend.models.mixins import (
    CreatedUpdatedMixin,
    ConfidentialPolicyMixin,
)


class AbstractComment(CreatedUpdatedMixin, ConfidentialPolicyMixin):
    """
    Абстрактная модель комментариев.
    """

    name = models.TextField(verbose_name='Имя')
    email = models.EmailField(verbose_name='Электронная почта')
    text = models.TextField(verbose_name='Текст комментария')

    class Meta:
        abstract = True
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

    def __str__(self):
        return f'{self.name}: {self.text[:50]}'
