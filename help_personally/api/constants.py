"""Константы."""

from drf_yasg import openapi
from dataclasses import dataclass

GALLERY_DEFAULT_LIMIT: int = 6
GALLERY_MAX_LIMIT: int = 6
NEED_HELP_TOO_SLICE: int = 10  # NeedHelpTooViewSet
WHOM_WE_HELPED_DEFAULT_LIMIT: int = 20

CITIES_NUMBER: int = 20


@dataclass(frozen=True)
class EmailConstants:
    """Константы для email-уведомлений."""

    VOLUNTEER: str = 'Ваша заявка на участие в волонтерской программе принята'
    VOLUNTEER_ADMIN: str = 'Поступила новая заявка от волонтера'
    FAMILY: str = 'Ваша заявка на получение помощи принята'
    FAMILY_ADMIN: str = 'Поступила новая заявка на получение помощи'
    EMAIL_TO_VOLUNTEER: str = 'участие в программе волонтёров'
    EMAIL_TO_FAMILY: str = 'получение помощи'


@dataclass(frozen=True)
class SupportUsGalleryConstants:
    """Константы для модели SupportUsGallery.

    IMAGES_ON_PAGE: int - Количество картинок на страницу
    PAGINATION_OFFSET: int - Смещение (skip) для пагинации
    """

    IMAGES_ON_PAGE: int = 6
    PAGINATION_OFFSET: int = 0


@dataclass(frozen=True)
class FamilyApplicationsListConstants:
    """Константы для списка заявок.

    DEFAULT_LIMIT: int - Количество заявок по умолчанию.
    MAX_LIMIT: int - Максимальное количество заявок.
    """

    DEFAULT_LIMIT: int = 10
    MAX_LIMIT: int = 100


@dataclass(frozen=True)
class FamilyRequestPaginationConstants:
    """Константы для пагинации главной страницы.

    PAGE_SIZE: int - Число семей на странице.
    MAX_PAGE_SIZE: int - Максимальное число семей на странице.
    """

    PAGE_SIZE: int = 5
    MAX_PAGE_SIZE: int = 20


header_schema = openapi.Schema(
    type=openapi.TYPE_OBJECT,
    properties={
        'Vary': openapi.Schema(
            type=openapi.TYPE_STRING, description='string', default='Accept, Cookie'
        ),
        'Allow': openapi.Schema(
            type=openapi.TYPE_STRING, description='string', default='POST, OPTIONS'
        ),
        'X-Frame-Options': openapi.Schema(
            type=openapi.TYPE_STRING, description='string', default='SAMEORIGIN'
        ),
        'Content-Length': openapi.Schema(
            type=openapi.TYPE_STRING, description='string', default='0'
        ),
        'X-Content-Type-Options': openapi.Schema(
            type=openapi.TYPE_STRING, description='string', default='nosniff'
        ),
        'Referrer-Policy': openapi.Schema(
            type=openapi.TYPE_STRING, description='string', default='same-origin'
        ),
        'Cross-Origin-Opener-Policy': openapi.Schema(
            type=openapi.TYPE_STRING, description='string', default='same-origin'
        ),
    },
)

YOOKASSA_ENDPOINT = 'https://api.yookassa.ru/v3/payments/'
PAYMENT_LIST_PERIOD = 3
PAYMENT_LIST_LIMIT = 30
PAYMENT_JSON = {
    'amount': {'value': '900.00', 'currency': 'RUB'},
    'payment_method_data': {'type': 'bank_card'},
    'capture': 'true',
    'confirmation': {
        'type': 'redirect',
        'return_url': 'https://unevenly-seasoned-cat.cloudpub.ru/admin/backend/donation/',
    },
    'description': 'Заказ №889',
    'metadata': {
        'family_request_id': '16',
        'first_name': 'Уасья',
        'email': 'user@somewhere.org',
    },
}
