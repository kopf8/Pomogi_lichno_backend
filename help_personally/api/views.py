from rest_framework import viewsets

from backend.models import Requisites, Contacts
from .serializers import RequisitesSerializer, ContactsSerializer


class RequisitesViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Requisites.objects.all()
    serializer_class = RequisitesSerializer


class ContactsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Contacts.objects.all()
    serializer_class = ContactsSerializer
