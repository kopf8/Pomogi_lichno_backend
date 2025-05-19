from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    RequisitesViewSet,
    ContactsViewSet,
    QuestionBlockViewSet,
    ReportsViewSet,
    DocumentViewSet,
    TeamMemberViewSet,
)

router_v1 = DefaultRouter()
router_v1.register(r'requisites', RequisitesViewSet, basename='requisites')
router_v1.register(r'contacts', ContactsViewSet, basename='contacts')
router_v1.register(r'questions', QuestionBlockViewSet, basename='questions')
router_v1.register(r'documents', DocumentViewSet, basename='documents')
router_v1.register(r'reports', ReportsViewSet, basename='reports')
router_v1.register(r'team_members', TeamMemberViewSet, basename='team_members')

urlpatterns = [
    path('v1/', include(router_v1.urls)),
    path(
        'reports/<int:pk>/download/',
        ReportsViewSet.as_view({'get': 'download'}),
        name='report-download',
    ),
]
