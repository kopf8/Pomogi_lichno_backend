from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import RequisitesViewSet, DocumentViewSet

router_v1 = DefaultRouter()
router_v1.register(r'requisites', RequisitesViewSet, basename='requisites')
router_v1.register(r'documents', DocumentViewSet, basename='documents')

urlpatterns = [
    path('v1/', include(router_v1.urls)),
]
