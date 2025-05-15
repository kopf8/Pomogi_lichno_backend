"""Константы."""
from dataclasses import dataclass

NAME_MAX_LENGTH: int = 200
EMAIL_MAX_LENGTH: int = 300
PASSWORD_MAX_LENGTH: int = 128
TEXT_MAX_LENGTH: int = 500
SHORT_TEXT_MAX_LENGTH: int = 50
MONEY_MAX_DIGITS = 12
MONEY_DECIMAL_DIGITS = 2

KPP_BIK_MAX_LENGTH: int = 9
MAX_LENGTH: int = 100
ACCOUNT_MAX_LENGTH: int = 20
INN_MAX_LENGTH: int = 12
OGRN_MAX_LENGTH: int = 15
YEARS_MAX_LENGTH: int = 4


@dataclass(frozen=True)
class DomainNames:
    """Доменные имена."""

    TELEGRAM: tuple[str] = ('t.me', 'telegram')
    VK: tuple[str] = ('vk.com', 'ВКонтакте')
    YOUTUBE: tuple[str] = ('youtube.com', 'YouTube')
    OK: tuple[str] = ('ok.ru', 'Одноклассники')


@dataclass(frozen=True)
class CoordinateConstants:
    """Константы для координат.

    LATITUDE_MIN: int - Минимальное значение широты.
    LATITUDE_MAX: int - Максимальное значение широты.
    LONGITUDE_MIN: int - Минимальное значение долготы.
    LONGITUDE_MAX: int - Максимальное значение долготы.
    MAX_DIGITS: int - Количество знаков.
    DECIMAL_PLACES: int - Количество знаков после запятой.
    """

    LATITUDE_MIN: int = -90
    LATITUDE_MAX: int = 90
    LONGITUDE_MIN: int = -180
    LONGITUDE_MAX: int = 180
    MAX_DIGITS: int = 9
    DECIMAL_PLACES: int = 6
