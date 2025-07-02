from django.db import models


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
        return f'{self.tons_donated} {self.get_tons_text()} продуктов передано, '

    # Методы для получения правильного склонения числительных в текстовом представлении
    def get_tons_text(self):
        return (
            self._get_plural_text(self.tons_donated, 'тонна', 'тонны', 'тонн')
            + ' продуктов передано'
        )

    def _get_plural_text(self, number, form1, form2, form3):
        n = abs(number) % 100
        n1 = n % 10
        if 10 < n < 20:
            return f'{form3}'
        if 1 < n1 < 5:
            return f'{form2}'
        if n1 == 1:
            return f'{form1}'
        return f'{form3}'
