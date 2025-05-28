from django.db import models
from django.utils.translation import gettext_lazy as _

from .custom_user import CustomUser


class BaseComment(models.Model):
    """
    Абстрактная модель комментариев.
    """

    user = models.ForeignKey(
        CustomUser, on_delete=models.CASCADE, verbose_name=_('Пользователь')
    )
    content = models.TextField(_('Текст комментария'))
    created_at = models.DateTimeField(_('Дата создания'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Дата обновления'), auto_now=True)

    class Meta:
        abstract = True
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

    def __str__(self):
        return f'{self.user.username}: {self.content[:50]}'
