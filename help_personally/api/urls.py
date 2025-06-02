from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    RequisitesViewSet,
    ContactsViewSet,
    QuestionBlockViewSet,
    ReportsViewSet,
    DocumentViewSet,
    AboutTextViewSet,
    GalleryViewSet,
    TeamMemberViewSet,
    VolunteerApplicationViewSet,
    AboutImageViewSet,
    FamilyApplicationViewSet,
    BlogViewSet,
    BlogCommentViewSet,
)

router_v1 = DefaultRouter()
router_v1.register(r'requisites', RequisitesViewSet, basename='requisites')
router_v1.register(r'contacts', ContactsViewSet, basename='contacts')
router_v1.register(r'questions', QuestionBlockViewSet, basename='questions')
router_v1.register(r'documents', DocumentViewSet, basename='documents')
router_v1.register(r'reports', ReportsViewSet, basename='reports')
router_v1.register(r'about/support_us_gallery', GalleryViewSet, basename='gallery')
router_v1.register(r'about', AboutTextViewSet, basename='about')
router_v1.register(r'image', AboutImageViewSet, basename='image')
router_v1.register(r'team_members', TeamMemberViewSet, basename='team_members')
router_v1.register(r'blog', BlogViewSet, basename='blog')
router_v1.register(
    r'blog/(?P<blog_id>[\d]+)/comments', BlogCommentViewSet, basename='blog-comments'
)
router_v1.register(
    r'volunteer-applications',
    VolunteerApplicationViewSet,
    basename='volunteer-application',
)
router_v1.register(
    r'family-applications',
    FamilyApplicationViewSet,
    basename='family-application',
)

urlpatterns = [
    path('v1/', include(router_v1.urls)),
]
