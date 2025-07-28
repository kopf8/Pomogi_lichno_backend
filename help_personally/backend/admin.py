from django.contrib import admin
from django.contrib.auth import get_user_model
from django.core.exceptions import PermissionDenied
from django.utils.html import format_html, mark_safe
from django.db.models import F, Sum


from .models import (
    Contacts,
    Document,
    FamilyCard,
    Reports,
    Requisites,
    FrequentQuestion,
    TeamMember,
    TeamMemberTitle,
    FamilyApplication,
    FamilyImage,
    FamilyRequest,
    AboutImage,
    VolunteerApplication,
    Blog,
    Gallery,
    GalleryImage,
    RequestImage,
    MDContent,
    BlogComment,
    SocialLink,
    Question,
    FamilyCardComments,
    HelpedOffline,
    VkVideoLink,
    HelpedOnline,
    HelpPersonally,
    ShareLink,
    Donation,
    Settings,
)


admin.site.empty_value_display = 'Не задано'
User = get_user_model()


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    ordering = ('id',)


class GalleryImageInline(admin.TabularInline):
    model = GalleryImage
    extra = 0
    readonly_fields = ('image_preview',)

    fieldsets = (
        (
            None,
            {
                'fields': (
                    'image_preview',
                    'image_file',
                )
            },
        ),
    )

    def image_preview(self, obj):
        if obj.image:
            return mark_safe(
                f'<img src="{obj.image_file.url}" style="max-height:200px;" />'
            )
        return '–'

    image_preview.short_description = 'Текущее фото'  # type:ignore


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'description',
    )
    inlines = (GalleryImageInline,)


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    """Регистрация админ. страницы пользователей."""

    ordering = ['id']
    readonly_fields = ['id', 'password', 'last_login']

    filter_horizontal = (
        'groups',
        'user_permissions',
    )
    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'phone',
    )


@admin.register(Reports)
class ReportsAdmin(admin.ModelAdmin):
    list_display = (
        'year',
        'file_size_display',
        'created_at',
        'updated_at',
        'pdf_link',
    )
    list_filter = ('year',)
    search_fields = (
        'year',
        'pdf_file',
    )
    readonly_fields = (
        'file_size',
        'created_at',
        'updated_at',
    )

    def file_size_display(self, obj):
        if obj.file_size:
            return f'{obj.file_size // 1024} KB'
        return '-'

    file_size_display.short_description = 'Размер файла'  # type:ignore

    def pdf_link(self, obj):
        if obj.pdf_file:
            return format_html(
                '<a href="{}" target="_blank">Просмотреть отчёт</a>', obj.pdf_file.url
            )
        return '-'

    pdf_link.short_description = 'Ссылка на файл'  # type:ignore


@admin.register(Requisites)
class RequisitesAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'inn',
        'kpp',
        'ogrn',
        'current_account',
        'bik',
        'bank',
        'executive_director',
        'email',
        'correspondent_account',
        'address',
    )
    list_editable = (
        'current_account',
        'bik',
        'bank',
        'correspondent_account',
        'address',
    )


@admin.register(Contacts)
class ContactsAdmin(admin.ModelAdmin):
    list_display = (
        'contact_type',
        'title',
        'details',
    )


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'member_title',
        'photo',
    )


@admin.register(TeamMemberTitle)
class TeamMemberTitleAdmin(admin.ModelAdmin):
    list_display = ('name',)


@admin.register(FamilyImage)
class FamilyImageAdmin(admin.ModelAdmin):
    ordering = ('id',)


class FamilyImageInline(admin.TabularInline):
    model = FamilyImage
    extra = 0
    readonly_fields = ('image_preview',)

    fieldsets = (
        (
            None,
            {
                'fields': (
                    'image_preview',
                    'image',
                )
            },
        ),
    )

    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="max-height:200px;" />')
        return '–'

    image_preview.short_description = 'Текущее фото'  # type:ignore


@admin.register(FamilyCard)
class FamilyCardAdmin(admin.ModelAdmin):
    inlines = [
        FamilyImageInline,
    ]
    list_display = (
        'family_name',
        'is_closed',
        'created_at',
        'updated_at',
        'current_amount',
    )
    readonly_fields = [
        'created_at',
        'updated_at',
    ]

    def __str__(self):
        return (
            f'{self.family_name} '
            f'| created at: {self.created_at} | is closed: '
            f'{self.is_closed}'
        )

    def current_amount(self, obj):
        value__sum = (
            Donation.objects.all()
            .prefetch_related('family_request')
            .filter(family_request__family=obj.id)
            .aggregate(Sum(F('value')))
        )
        return float(value__sum['value__sum']) if value__sum['value__sum'] else None

    current_amount.short_description = 'Всего собрано'  # type:ignore


@admin.register(FamilyApplication)
class FamilyApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'district',
        'address',
        'status',
        'created_at',
        'first_name',
        'last_name',
        'middle_name',
        'phone',
        'email',
        'city',
    )
    ordering = ('-created_at',)
    readonly_fields = (
        'created_at',
        'updated_at',
    )


@admin.register(RequestImage)
class RequestImageAdmin(admin.ModelAdmin):
    pass


class RequestImageInline(admin.TabularInline):
    model = RequestImage
    extra = 0
    readonly_fields = ('image_preview',)

    fieldsets = (
        (
            None,
            {
                'fields': (
                    'image_preview',
                    'image',
                )
            },
        ),
    )

    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="max-height:200px;" />')
        return '–'

    image_preview.short_description = 'Текущее фото'  # type:ignore


class DonationInline(admin.TabularInline):
    model = FamilyRequest.donation.through
    extra = 0


@admin.register(FamilyRequest)
class FamilyRequestAdmin(admin.ModelAdmin):
    list_display = (
        'family__family_name',
        'total_amount',
        'current_amount',
        'header',
        'created_at',
        'updated_at',
        'get_status_display',
        'publish_request',
        'publish_result',
        'result_text',
    )
    ordering = ('family__family_name',)
    readonly_fields = (
        'created_at',
        'updated_at',
    )
    inlines = (RequestImageInline, DonationInline)
    list_filter = (
        'publish_request',
        'publish_result',
    )

    def current_amount(self, obj):
        value__sum = Donation.objects.filter(family_request=obj.id).aggregate(
            Sum(F('value'))
        )
        return float(value__sum['value__sum']) if value__sum['value__sum'] else None

    current_amount.short_description = 'Всего собрано'  # type:ignore


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    fields = (
        'name',
        'label',
        'show_on_docs_page',
        'thumbnail',
        'original_file',
    )
    list_display = (
        'name',
        'label',
        'show_on_docs_page',
        'thumbnail',
    )
    readonly_fields = ('thumbnail',)

    def thumbnail_preview(self, obj):
        if obj.thumbnail:
            return format_html('<img src="{}"/>', obj.thumbnail.url)
        return 'No image'


@admin.register(FrequentQuestion)
class FrequentQuestionAdmin(admin.ModelAdmin):
    list_display = ('question', 'answer')


@admin.register(AboutImage)
class AboutImageAdmin(admin.ModelAdmin):
    ordering = (
        'image',
        'created_at',
        'image_size',
    )
    readonly_fields = (
        'created_at',
        'updated_at',
        'image_size',
    )


@admin.register(VolunteerApplication)
class VolunteerApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'last_name',
        'first_name',
        'middle_name',
        'birth_date',
        'work',
        'previous_org',
        'experience',
        'is_in_work',
        'created_at',
        'phone',
        'email',
        'city',
    )
    ordering = ('-created_at',)
    readonly_fields = (
        'created_at',
        'updated_at',
    )


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'image',
        'created_at',
        'updated_at',
    )
    readonly_fields = ('created_at', 'link')


@admin.register(MDContent)
class MDContentAdmin(admin.ModelAdmin):
    ordering = ('title',)
    list_display = (
        'title',
        'slug',
        'created_at',
        'updated_at',
    )
    readonly_fields = (
        'created_at',
        'updated_at',
        'slug',
    )

    def has_delete_permission(self, request, obj=None):
        return False

    def has_add_permission(self, request, obj=None):
        return False

    def delete_model(self, request, obj):
        raise PermissionDenied('Удаление запрещено')

    def delete_queryset(self, request, queryset):
        raise PermissionDenied('Удаление запрещено')


@admin.register(BlogComment)
class BlogCommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'blog', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'created_at')
    ordering = ('-created_at',)


@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = (
        'label',
        'link',
        'icon',
    )


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'phone',
        'email',
        'city',
        'accept_confidential_policy',
        'created_at',
    )
    ordering = ('-created_at',)
    list_filter = ('created_at',)


@admin.register(FamilyCardComments)
class FamilyCardCommentsAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'family', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'created_at')
    ordering = ('-created_at',)


@admin.register(HelpedOffline)
class HelpedOfflineAdmin(admin.ModelAdmin):
    list_display = ('tons_donated', 'families_helped', 'updated_at')
    fields = ('tons_donated', 'families_helped')
    ordering = ('-updated_at',)


@admin.register(VkVideoLink)
class VkVideoLinkAdmin(admin.ModelAdmin):
    list_display = ('title', 'link', 'order', 'count', 'uploaded_at', 'get_image')
    readonly_fields = (
        'get_image',
        'created_at',
        'updated_at',
        'count',
    )
    ordering = (
        'order',
        '-updated_at',
    )

    def get_image(self, obj):
        if obj.thumbnail_preview:
            return mark_safe(
                f'<img src="{obj.thumbnail_preview.url}" style="max-height:100px;" />'
            )
        return '–'

    get_image.short_description = 'Первый кадр(превью)'  # type:ignore


@admin.register(HelpedOnline)
class HelpedOnlineAdmin(admin.ModelAdmin):
    list_display = ('tons_donated',)
    fields = ('tons_donated',)
    ordering = ('-updated_at',)


@admin.register(HelpPersonally)
class HelpPersonallyAdmin(admin.ModelAdmin):
    list_display = (
        'first_name',
        'last_name',
        'phone',
        'email',
        'city',
        'family',
        'description_help',
        'accept_confidential_policy',
        'created_at',
    )
    readonly_fields = (
        'created_at',
        'updated_at',
    )
    ordering = ('-created_at',)


@admin.register(ShareLink)
class ShareLinkAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'icon',
        'label',
        'link',
        'count',
    )
    ordering = ('-id',)


class FamilyRequestInline(admin.TabularInline):
    model = Donation.family_request.through
    extra = 0

    def has_change_permission(self, request, obj):
        return False

    def has_add_permission(self, request, obj):
        return False

    def has_delete_permission(self, request, obj):
        return False


class AddFamilyRequestInline(admin.TabularInline):
    model = Donation.family_request.through
    extra = 0

    def has_change_permission(self, request, obj):
        return False

    def has_view_permission(self, request, obj=None):
        return False


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    exclude = ('family_request',)
    inlines = (FamilyRequestInline,)
    list_display = (
        'id',
        'yookassa_created_at',
        'value',
        'description',
        'offline',
        'created_at',
        'first_name',
        'payment_method',
    )
    readonly_fields = [
        'created_at',
        'updated_at',
    ]
    ordering = ('-yookassa_created_at',)


@admin.register(Settings)
class SettingsAdmin(admin.ModelAdmin):
    list_display = ('key', 'value', 'scope')
    search_fields = ('key', 'value')
    list_filter = ('scope',)
    ordering = ('scope', 'key')  # Сначала по scope, потом по key
