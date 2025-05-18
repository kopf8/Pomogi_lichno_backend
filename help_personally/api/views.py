from django.http import FileResponse
from rest_framework import viewsets
from rest_framework.decorators import action

from backend.models import (
    Requisites,
    Contacts,
    QuestionBlock,
    Reports,
    TeamMember,
)
from .serializers import (
    RequisitesSerializer,
    ContactsSerializer,
    QuestionBlockSerializer,
    ReportsSerializer,
    TeamMemberSerializer,
)


class RequisitesViewSet(viewsets.ReadOnlyModelViewSet):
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


# class DocumentViewSet(viewsets.ReadOnlyModelViewSet):
#     queryset = Document.objects.all()
#     serializer_class = DocumentSerializer


class ReportsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Reports.objects.all().order_by('-year')
    serializer_class = ReportsSerializer

    @action(detail=True, methods=['get'])
    def download(self, request, pk=None):
        report = self.get_object()
        return FileResponse(report.pdf_file, as_attachment=True)


class TeamMemberViewSet(viewsets.ReadOnlyModelViewSet):
    """Вьюсет для получения членов команды (только чтение).

    Предоставляет эндпоинты:
    - `list`: список всех членов;
    - `retrieve`: получение члена команды по ID.

    Использует сериализатор `TeamMemberSerializer`.
    """

    queryset = TeamMember.objects.select_related('position').all()
    serializer_class = TeamMemberSerializer
