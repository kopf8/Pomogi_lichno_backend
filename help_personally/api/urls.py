from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    RequisitesViewSet,
    ContactsViewSet,
    ReportsViewSet,
    DocumentViewSet,
    SupportUsGalleryViewSet,
    TeamMemberViewSet,
    VolunteerApplicationViewSet,
    AboutImageViewSet,
    FamilyApplicationViewSet,
    BlogViewSet,
    MDContentViewSet,
    BlogCommentViewSet,
    SocialLinkViewSet,
    FamilyRequestResultViewSet,
    PhotoReportViewSet,
    HelpedOfflineViewSet,
    FamilyApplicationsListViewSet,
)

router_v1 = DefaultRouter()
router_v1.register(r'requisites', RequisitesViewSet, basename='requisites')
router_v1.register(r'contacts', ContactsViewSet, basename='contacts')
router_v1.register(r'document', DocumentViewSet, basename='document')
router_v1.register(r'reports', ReportsViewSet, basename='reports')
router_v1.register(r'image', AboutImageViewSet, basename='image')
router_v1.register(r'team_members', TeamMemberViewSet, basename='team_members')
router_v1.register(
    r'support_us_gallery',
    SupportUsGalleryViewSet,
    basename='support_us_gallery',
)
router_v1.register(r'about_image', AboutImageViewSet, basename='about_image')
router_v1.register(r'team_member', TeamMemberViewSet, basename='team_member')
router_v1.register(r'blog', BlogViewSet, basename='blog')
router_v1.register(r'content', MDContentViewSet, basename='content')
router_v1.register(
    r'blog/(?P<blog_id>[\d]+)/comments', BlogCommentViewSet, basename='blog-comments'
)
router_v1.register(
    r'volunteer-application',
    VolunteerApplicationViewSet,
    basename='volunteer-application',
)
router_v1.register(
    r'family-application',
    FamilyApplicationViewSet,
    basename='family-application',
)
router_v1.register(r'social_links', SocialLinkViewSet, basename='social_links')

router_v1.register(
    r'whom_we_helped', FamilyRequestResultViewSet, basename='whom_we_helped'
)

router_v1.register(r'photoreport', PhotoReportViewSet, basename='photoreport')

router_v1.register(r'helped_offline', HelpedOfflineViewSet, basename='helped_offline')

router_v1.register(
    r'family_applications_list',
    FamilyApplicationsListViewSet,
    basename='family_applications_list',
)

urlpatterns = [
    path('v1/', include(router_v1.urls)),
]
