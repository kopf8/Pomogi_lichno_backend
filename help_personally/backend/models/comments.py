from django.db import models


class BaseComment(models.Model):
    """
    Абстрактная модель комментариев.
    """

    name = models.TextField(verbose_name='Имя')
    email = models.EmailField(verbose_name='Электронная почта')
    text = models.TextField(verbose_name='Текст комментария')
    accept_confidential_policy = models.BooleanField(
        default=False,
        verbose_name='Согласие с политикой конфиденциальности',
        help_text='Согласие с политикой конфиденциальности.',
    )

    class Meta:
        abstract = True
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

    def __str__(self):
        return f'{self.name}: {self.text[:50]}'
