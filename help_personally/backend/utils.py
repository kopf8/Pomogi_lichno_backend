"""Для хранения вспомогательных классов и функций проекта."""


class HelpedOnlineHelper:
    """Класс-помощник для модели HelpedOnline и блока "Помогли онлайн"."""

    @staticmethod
    def _get_plural_text(number, form1, form2, form3):
        n = abs(number) % 100
        n1 = n % 10
        if 10 < n < 20:
            return form3
        if 1 < n1 < 5:
            return form2
        if n1 == 1:
            return form1
        return form3

    @classmethod
    def get_tons_text(cls, tons_count):
        return (
            cls._get_plural_text(tons_count, 'тонна', 'тонны', 'тонн')
            + ' продуктов передано'
        )

    @classmethod
    def get_applications_received(cls, count):
        return cls._get_plural_text(
            count, 'заявка получена', 'заявки получены', 'заявок получено'
        )

    @classmethod
    def get_applications_processed(cls, count):
        return cls._get_plural_text(
            count, 'заявка обработана', 'заявки обработаны', 'заявок обработано'
        )
