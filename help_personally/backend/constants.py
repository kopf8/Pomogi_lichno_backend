"""Константы."""

from dataclasses import dataclass

NAME_MAX_LENGTH: int = 200
EMAIL_MAX_LENGTH: int = 300
PASSWORD_MAX_LENGTH: int = 128

MONEY_MAX_DIGITS: int = 12
MONEY_DECIMAL_DIGITS: int = 2

URL_MAX_LENGTH: int = 300
IMAGE_MAX_WIDTH: int = 2_000
IMAGE_MAX_HEIGHT: int = 2_000
IMAGE_QUALITY: int = 85

BLOG_TITLE_MAX_LENGTH: int = 100
YEARS_MAX_LENGTH: int = 4

FREQUENT_QUESTION_MAX_LENGTH = 100
FAQ_SLUG_MAX_LENGTH: int = 10

FAMILY_HISTORY_MAX_LENGTH: int = 2_500
FAMILY_NEWS_MAX_LENGTH: int = 2_500


@dataclass(frozen=True)
class DomainNames:
    """Доменные имена."""

    TELEGRAM: tuple[str, str] = ('t.me', 'telegram')
    VK: tuple[str, str] = ('vk.com', 'ВКонтакте')
    YOUTUBE: tuple[str, str] = ('youtube.com', 'YouTube')
    OK: tuple[str, str] = ('ok.ru', 'Одноклассники')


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


@dataclass(frozen=True)
class ContactsConstants:
    """Константы для модели Contacts.

    MAX_LENGTH_LABEL: int - Максимальная длина значений поля label.
    MAX_LENGTH_LABEL_CONTACT_TYPE: int - Максимальная длина значений поля contact_type.
    """

    MAX_LENGTH_LABEL: int = 100
    MAX_LENGTH_LABEL_CONTACT_TYPE: int = 20
    HELP_TEXT_DETAILS: str = (
        'Список значений в формате JSON. '
        'Необходимо указывать в квадратных скобках и перечислять значения '
        'через запятую, например: ["value1", "value2"]. '
        'Значения должны быть в двойных кавычках.'
    )


@dataclass(frozen=True)
class AboutConstants:
    """Константы для модели About.

    MAX_LENGTH_TEXT: int - Максимальная длина значений поля text.
    DEFAULT_TEXT: str - Значение поля text по умолчанию.
    """

    MAX_LENGTH_TEXT: int = 3000
    DEFAULT_TEXT: str = '# Фонд "Помоги лично"'


@dataclass(frozen=True)
class TeamMemberConstants:
    """Константы для модели TeamMember.

    MAX_LENGTH_NAME: int - Максимальная длина значений поля name.
    MAX_LENGTH_POSITION: int - Максимальная длина значений поля position.
    """

    MAX_LENGTH_NAME: int = 100
    MAX_LENGTH_POSITION: int = 100


@dataclass(frozen=True)
class ContentConstants:
    """Константы для модели MDContent

    MAX_LENGTH_TEXT: int - Максимальная длина значений поля text.
    MAX_LENGTH_SLUG: int - Максимальная длина значений поля slug (по нему будем\
    получать контент через api).
    MAX_LENGTH_TITLE: int - Максимальная длина значений поля title - заголовок для \
    контенкта странички и название блока в админке одновременно.
    """

    MAX_LENGTH_TEXT: int = 5000
    MAX_LENGTH_SLUG: int = 100
    MAX_LENGTH_TITLE: int = 255


@dataclass(frozen=True)
class SocialLinkConstants:
    """Константы для моделей SocialLink и ShareLink.

    MAX_LENGTH_LABEL: int - Максимальная длина значений поля label.
    MAX_LENGTH_ICON: int - Максимальная длина значений поля icon.
    MAX_LENGTH_SLUG: int - Максимальная длина значений поля slug.
    MAX_LENGTH_LINK: int - Максимальная длина значений поля link.
    """

    MAX_LENGTH_LABEL: int = 255
    MAX_LENGTH_ICON: int = 100
    MAX_LENGTH_SLUG: int = 50
    MAX_LENGTH_LINK: int = 100


@dataclass(frozen=True)
class AboutImageConst:
    """Константы для модели AboutImage"""

    MAX_LENGTH_TITLE: int = 25


@dataclass(frozen=True)
class RequisitesConst:
    """Константы для реквизитов.

    KPP_BIK_MAX_LENGTH: Максимальное кол-во символов для КПП и БИК.
    ACCOUNT_MAX_LENGTH: Максимальное кол-во символов для Аккаунта.
    INN_MAX_LENGTH: Максимальное кол-во символов для ИНН.
    OGRN_MAX_LENGTH: Максимальное кол-во символов для ОГРН.
    BANK_MAX_LENGTH: Максимальное кол-во символов для банка.
    MAX_LENGTH: Максимальное кол-во символов для Названия и ФИО.

    """

    KPP_BIK_MAX_LENGTH: int = 9
    ACCOUNT_MAX_LENGTH: int = 20
    INN_MAX_LENGTH: int = 12
    OGRN_MAX_LENGTH: int = 15
    BANK_MAX_LENGTH: int = 50
    MAX_LENGTH: int = 100


@dataclass(frozen=True)
class DocumentConst:
    """

    DOCUMENT_THUMBNAIL_MAX_WIDTH: Максимальное ширина изображения
    DOCUMENT_THUMBNAIL_MAX_HEIGHT: Максимальная длина изображения
    DOCUMENT_NAME_MAX_LENGTH: Максимальное кол-во символов названия
    DOCUMENT_THUMBNAIL_DEFAULT_EXTENSION: Формат превью.

    """

    DOCUMENT_THUMBNAIL_MAX_WIDTH: int = 420
    DOCUMENT_THUMBNAIL_MAX_HEIGHT: int = 592
    DOCUMENT_NAME_MAX_LENGTH: int = 40
    DOCUMENT_THUMBNAIL_DEFAULT_EXTENSION: str = 'JPEG'
    LABEL_CHOICES = dict(
        oferta='Оферта',
        privacy='Политика конфиденциальности',
        consent='Согласие на обработку персональных данных',
        egrul='Выписка из ЕГРЮЛ',
        inn='Свидетельство ИНН',
        ogrn='Свидетельство ОГРН',
        cookies='Политика cookies',
    )
    HELP_TEXT_LABEL: str = (
        'URL-совместимый текстовый id документа. Выбор из предустановленных значений.'
    )
    HELP_TEXT_SHOW: str = (
        'Включает/выключает отображение данного документа '
        'в разделе "Документы" на сайте.'
    )


@dataclass(frozen=True)
class SizeFileImageConst:
    """

    MAX_FILE_SIZE: int = 50 * 1024 * 1024  # 50MB for PDF reports
    MAX_IMAGE_SIZE: int = 10 * 1024 * 1024  # 10MB for images

    """

    MAX_FILE_SIZE: int = 50 * 1024 * 1024  # 50MB for PDF reports
    MAX_IMAGE_SIZE: int = 10 * 1024 * 1024  # 10MB for Image


@dataclass(frozen=True)
class LimitTextFieldConst:
    """Ограничение текстовых полей.

    TEXT_MAX_LENGTH: int = 500
    SHORT_TEXT_MAX_LENGTH: int = 350
    LONG_TEXT_MAX_LENGTH: int = 4_000
    DESC_HELP_FIELD: int = 1_500

    """

    TEXT_MAX_LENGTH: int = 500
    SHORT_TEXT_MAX_LENGTH: int = 350
    LONG_TEXT_MAX_LENGTH: int = 4_000
    DESC_HELP_FIELD: int = 1_500
