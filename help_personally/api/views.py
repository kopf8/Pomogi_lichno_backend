from rest_framework import viewsets

from backend.models import Requisites, Document
from .serializers import RequisitesSerializer, DocumentSerializer


class RequisitesViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Requisites.objects.all()
    serializer_class = RequisitesSerializer


class DocumentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer
