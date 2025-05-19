from django.http import FileResponse
from rest_framework import viewsets
from rest_framework.decorators import action

from backend.models import (
    Requisites,
    Contacts,
    QuestionBlock,
    Reports,
    Document,
    AboutText,
)
from .serializers import (
    RequisitesSerializer,
    ContactsSerializer,
    QuestionBlockSerializer,
    ReportsSerializer,
    DocumentSerializer,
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
    """Вьюсет для получения отчетов (только чтение)."""

    queryset = Reports.objects.all().order_by('-year')
    serializer_class = ReportsSerializer

    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        report = self.get_object()
        return FileResponse(report.pdf_file, as_attachment=True)


class AboutTextViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для чтения информации о фонде."""

    queryset = AboutText.objects.all().order_by('-id')
    serializer_class = AboutTextSerializer
