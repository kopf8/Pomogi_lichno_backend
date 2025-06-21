"""Константы."""

from dataclasses import dataclass

GALLERY_DEFAULT_LIMIT: int = 6
GALLERY_MAX_LIMIT: int = 6

WHOM_WE_HELPED_DEFAULT_LIMIT: int = 20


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
