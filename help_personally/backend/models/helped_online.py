from django.db import models

from backend.utils import HelpedOnlineHelper


class HelpedOnline(models.Model):
    """Модель для хранения статистики по количеству переданных онлайн тонн продуктов."""

    tons_donated = models.PositiveIntegerField(verbose_name='Количество тонн продуктов')
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name='Дата последнего обновления'
    )

    class Meta:
        verbose_name = (
            'Статистика количества переданных тонн продуктов для блока "Помогли онлайн"'
        )
        verbose_name_plural = (
            'Статистики количества переданных тонн продуктов для блока "Помогли онлайн"'
        )

    def __str__(self):
        return (
            f'{self.tons_donated} {HelpedOnlineHelper.get_tons_text(self.tons_donated)}'
        )
