from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import RequisitesViewSet, ContactsViewSet


router_v1 = DefaultRouter()
router_v1.register(r'requisites', RequisitesViewSet, basename='requisites')
router_v1.register(r'contacts', ContactsViewSet, basename='contacts')

urlpatterns = [
    path('v1/', include(router_v1.urls)),
]
