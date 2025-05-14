from rest_framework import viewsets

from backend.models import Requisites
from .serializers import RequisitesSerializer


class RequisitesViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Requisites.objects.all()
    serializer_class = RequisitesSerializer
