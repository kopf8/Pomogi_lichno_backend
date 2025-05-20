"""Пагинация."""

from rest_framework.pagination import LimitOffsetPagination

from .constants import GALLERY_DEFAULT_LIMIT, GALLERY_MAX_LIMIT


class GalleryImagesPagination(LimitOffsetPagination):
    """Пагинация картинок галереи 'Нас поддерживают' страницы 'О фонде'"""

    default_limit = GALLERY_DEFAULT_LIMIT
    max_limit = GALLERY_MAX_LIMIT
