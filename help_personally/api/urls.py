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
    QuestionViewSet,
    FamilyRequestResultViewSet,
    PhotoReportViewSet,
    HelpedOfflineViewSet,
    FamilyApplicationsListViewSet,
    VkVideoLinkViewSet,
    HelpedOnlineViewSet,
    FaqViewSet,
    PersonallyHelpViewSet,
    NeedHelpTooViewSet,
    FamilyRequestViewSet,
    ShareLinkViewSet,
    DonationViewSet,
    DonationListViewSet,
    FrontendSettingsViewSet,
    BackendSettingsViewSet,
)

router_v1 = DefaultRouter()
router_v1.register(r'donation_list', DonationListViewSet, basename='donation_list')
router_v1.register(
    r'question_application', QuestionViewSet, basename='question_application'
)
router_v1.register(r'org_requisites', RequisitesViewSet, basename='org_requisites')
router_v1.register(r'contacts', ContactsViewSet, basename='contacts')
router_v1.register(r'document', DocumentViewSet, basename='document')
router_v1.register(r'org_reports_yearly', ReportsViewSet, basename='org_reports_yearly')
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
    r'application_volunteer',
    VolunteerApplicationViewSet,
    basename='application_volunteer',
)
router_v1.register(
    r'application_family',
    FamilyApplicationViewSet,
    basename='application_family',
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
router_v1.register(r'video_report', VkVideoLinkViewSet, basename='video_report')
router_v1.register(
    r'help_personally', PersonallyHelpViewSet, basename='help_personally'
)
router_v1.register(r'faq', FaqViewSet, basename='faq')
router_v1.register(
    r'they_need_help_too', NeedHelpTooViewSet, basename='they_need_help_too'
)

router_v1.register(r'helped_online', HelpedOnlineViewSet, basename='helped_online')

router_v1.register(r'family_request', FamilyRequestViewSet, basename='family_request')
router_v1.register(r'donation', DonationViewSet, basename='donation')

router_v1.register(
    r'settings/frontend', FrontendSettingsViewSet, basename='settings_frontend'
)
router_v1.register(
    r'settings/backend', BackendSettingsViewSet, basename='settings_backend'
)

urlpatterns = [
    path('v1/', include(router_v1.urls)),
    path('v1/share/', ShareLinkViewSet.as_view(), name='share'),
]
