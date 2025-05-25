from django.http import FileResponse
from rest_framework import viewsets
from rest_framework.decorators import action
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from backend.models import (
    Requisites,
    Contacts,
    QuestionBlock,
    Reports,
    Document,
    AboutImage,
    AboutText,
    Gallery,
    TeamMember,
    Blog,
)
from .serializers import (
    RequisitesSerializer,
    ContactsSerializer,
    QuestionBlockSerializer,
    ReportsSerializer,
    DocumentSerializer,
    AboutImageSerializer,
    AboutTextSerializer,
    GalleryImageSerializer,
    GallerySerializer,
    TeamMemberSerializer,
    BlogSerializer,
    BlogDetailSerializer,
)
from .pagination import GalleryImagesPagination, BlogPagination


class RequisitesViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для чтения Реквизитов."""

    queryset = Requisites.objects.all()
    serializer_class = RequisitesSerializer


class ContactsViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для получения контактной информации (только чтение).

    Предоставляет эндпоинты:
    - `list`: список всех контактов;
    - `retrieve`: получение одного контакта по ID.

    Использует сериализатор `ContactsSerializer`.
    """

    queryset = Contacts.objects.all()
    serializer_class = ContactsSerializer


class QuestionBlockViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для получения блока с вопросами (только чтение).

    Предоставляет эндпоинты:
    - `list`: список всех блоков;
    - `retrieve`: получение одного блока по ID.

    Использует сериализатор `QuestionBlockSerializer`.
    """

    queryset = QuestionBlock.objects.all()
    serializer_class = QuestionBlockSerializer


class DocumentViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для чтения документов."""

    queryset = Document.objects.all()
    serializer_class = DocumentSerializer


class ReportsViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для получения отчетов (только чтение).

    Предоставляет эндпоинты:
    - `list`: список всех отчетов;
    - `retrieve`: получение одного отчета по ID.
    - `download`: скачивание отчета в формате PDF.

    Использует сериализатор `ReportsSerializer`."""

    queryset = Reports.objects.all().order_by('-year')
    serializer_class = ReportsSerializer

    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        report = self.get_object()
        return FileResponse(report.pdf_file, as_attachment=True)


class AboutImageViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для чтения изображения о фонде."""

    queryset = AboutImage.objects.all()
    serializer_class = AboutImageSerializer


class AboutTextViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для чтения информации о фонде.

    Предоставляет эндпоинты:
    - `list`: список всех блоков;
    - `retrieve`: получение одного блока по ID.
    Использует сериализатор `AboutTextSerializer`."""

    queryset = AboutText.objects.all()
    serializer_class = AboutTextSerializer


class GalleryViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет галереи 'Нас поддерживают' страницы 'О фонде'."""

    queryset = Gallery.objects.all()
    serializer_class = GallerySerializer

    @swagger_auto_schema(
        operation_description='Получить из галереи (пагинация через offset/limit)',
        manual_parameters=[
            openapi.Parameter(
                name='limit',
                in_=openapi.IN_QUERY,
                description='Количество картинок на страницу (макс и по умолчанию = 6)',
                type=openapi.TYPE_INTEGER,
                default=6,
            ),
            openapi.Parameter(
                name='offset',
                in_=openapi.IN_QUERY,
                description='Смещение (skip) для пагинации',
                type=openapi.TYPE_INTEGER,
                default=0,
            ),
        ],
    )
    @action(detail=True, methods=['get'])
    def images(self, request, pk=None):
        gallery = self.get_object()
        images_qs = gallery.images.all()
        paginator = GalleryImagesPagination()
        page = paginator.paginate_queryset(images_qs, request)
        serializer = GalleryImageSerializer(
            page,
            many=True,
            context={'request': request},
        )
        return paginator.get_paginated_response(serializer.data)


class TeamMemberViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для получения членов команды (только чтение).

    Предоставляет эндпоинты:
    - `list`: список всех членов;
    - `retrieve`: получение члена команды по ID.

    Использует сериализатор `TeamMemberSerializer`.
    """

    queryset = TeamMember.objects.select_related('position').all()
    serializer_class = TeamMemberSerializer


class BlogViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для получения блога (только чтение)."""

    queryset = Blog.objects.all()
    pagination_class = BlogPagination

    def get_serializer_class(self):
        serializer_classes = {
            'retrieve': BlogDetailSerializer,
        }
        return serializer_classes.get(self.action, BlogSerializer)
