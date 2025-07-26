"""Пагинация."""

from rest_framework.pagination import LimitOffsetPagination, PageNumberPagination
from rest_framework.response import Response

from .constants import (
    GALLERY_DEFAULT_LIMIT,
    GALLERY_MAX_LIMIT,
    WHOM_WE_HELPED_DEFAULT_LIMIT,
    FamilyApplicationsListConstants,
    FamilyRequestPaginationConstants,
)


class GalleryImagesPagination(LimitOffsetPagination):
    """Пагинация картинок галереи 'Нас поддерживают' страницы 'О фонде'"""

    default_limit = GALLERY_DEFAULT_LIMIT
    max_limit = GALLERY_MAX_LIMIT


class BlogPagination(PageNumberPagination):
    """Пагинация постов блога"""

    page_size = 8
    page_query_param = 'page'

    def get_paginated_response(self, data):
        return Response(
            {
                'current': self.page.number,
                'count': self.page.paginator.count,
                'next': self.get_next_link(),
                'previous': self.get_previous_link(),
                'result': data,
            }
        )


class WhomWeHelpedPagination(PageNumberPagination):
    """Пагинация картинок галереи 'Кому помогли'"""

    page_size = WHOM_WE_HELPED_DEFAULT_LIMIT
    page_query_param = 'page'

    def get_paginated_response(self, data):
        return Response(
            {
                'current_page': self.page.number,
                'total_objects': self.page.paginator.count,
                'next_page': self.get_next_link(),
                'previous_page': self.get_previous_link(),
                'result': data,
            }
        )


class FamilyApplicationsListPagination(LimitOffsetPagination):
    """Пагинация списка заявок."""

    default_limit = FamilyApplicationsListConstants.DEFAULT_LIMIT
    max_limit = FamilyApplicationsListConstants.MAX_LIMIT


class FamilyRequestPagination(PageNumberPagination):
    """Пагинация главной страницы."""

    page_size = FamilyRequestPaginationConstants.PAGE_SIZE
    page_size_query_param = 'page_size'
    max_page_size = FamilyRequestPaginationConstants.MAX_PAGE_SIZE
