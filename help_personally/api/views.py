from django.http import FileResponse
from rest_framework import viewsets
from rest_framework.decorators import action

from backend.models import (
    Requisites,
    Contacts,
    QuestionBlock,
    Reports,
    Document,
    AboutImage,
    AboutText,
)
from .serializers import (
    RequisitesSerializer,
    ContactsSerializer,
    QuestionBlockSerializer,
    ReportsSerializer,
    DocumentSerializer,
    AboutImageSerializer,
    AboutTextSerializer,
)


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
    """Вьюсет для получения изображения о компании."""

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
