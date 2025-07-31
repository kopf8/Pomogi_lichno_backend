from django.db import models


class HelpedOffline(models.Model):
    """Модель для хранения статистики по пожертвованиям
    для вывода в блоке "Помогли офлайн"
    """

    tons_donated = models.PositiveIntegerField(verbose_name='Количество тонн продуктов')
    families_helped = models.PositiveIntegerField(
        verbose_name='Количество семей, получивших помощь'
    )
    updated_at = models.DateTimeField(
        auto_now=True, verbose_name='Дата последнего обновления'
    )

    class Meta:
        verbose_name = 'Статистика пожертвований для блока "Помогли офлайн"'
        verbose_name_plural = 'Статистики пожертвований для блока "Помогли офлайн"'

    def __str__(self):
        return (
            f'{self.tons_donated} {self.get_tons_text()} продуктов передано, '
            f'{self.families_helped} {self.get_families_text()} получили помощь'
        )

    # Методы для получения правильного склонения числительных в текстовом представлении
    def get_tons_text(self):
        return (
            self._get_plural_text(self.tons_donated, 'тонна', 'тонны', 'тонн')
            + ' продуктов передано'
        )

    def get_families_text(self):
        return (
            self._get_plural_text(
                self.families_helped,
                'семья получила',
                'семьи получили',
                'семей получило',
            )
            + ' помощь'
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
