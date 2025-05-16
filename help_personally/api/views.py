from rest_framework import viewsets

from backend.models import Requisites, Contacts, QuestionBlock
from .serializers import (RequisitesSerializer, ContactsSerializer,
                          QuestionBlockSerializer)


class RequisitesViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Requisites.objects.all()
    serializer_class = RequisitesSerializer


class ContactsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Contacts.objects.all()
    serializer_class = ContactsSerializer


class QuestionBlockViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = QuestionBlock.objects.all()
    serializer_class = QuestionBlockSerializer


# class DocumentViewSet(viewsets.ReadOnlyModelViewSet):
#     queryset = Document.objects.all()
#     serializer_class = DocumentSerializer
