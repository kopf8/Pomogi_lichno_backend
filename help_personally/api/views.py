from rest_framework import viewsets

from backend.models import (
    Requisites,
    Contacts,
    QuestionBlock,
)
from .serializers import (
    RequisitesSerializer,
    ContactsSerializer,
    QuestionBlockSerializer,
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
