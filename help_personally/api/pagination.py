"""Пагинация."""
from rest_framework.pagination import LimitOffsetPagination, PageNumberPagination

from .constants import (
    GALLERY_DEFAULT_LIMIT,
    GALLERY_MAX_LIMIT,
    WHOM_WE_HELPED_DEFAULT_LIMIT,
    WHOM_WE_HELPED_MAX_LIMIT,
)


class GalleryImagesPagination(LimitOffsetPagination):
    """Пагинация картинок галереи 'Нас поддерживают' страницы 'О фонде'"""

    default_limit = GALLERY_DEFAULT_LIMIT
    max_limit = GALLERY_MAX_LIMIT


class BlogPagination(PageNumberPagination):
    """Пагинация постов блога"""

    page_size = 8
    page_query_param = 'page'


class WhomWeHelpedPagination(LimitOffsetPagination):
    """Пагинация картинок галереи 'Кому помогли'"""

    default_limit = WHOM_WE_HELPED_DEFAULT_LIMIT
    max_limit = WHOM_WE_HELPED_MAX_LIMIT
