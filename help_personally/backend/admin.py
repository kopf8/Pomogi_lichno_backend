from django.contrib import admin
from django.contrib.auth import get_user_model
from django.utils.html import format_html


from .models import (
    Contacts,
    Document,
    QuestionBlock,
    FamilyCard,
    Reports,
    Requisites,
    FrequentQuestion,
    TeamMember,
    Position,
    FamilyApplication,
    FamilyImage,
    FamilyProject,
    AboutText,
    AboutImage,
    VolunteerApplication,
    Blog,
    Gallery,
    GalleryImage,
    FamilyDocument,
)


admin.site.empty_value_display = 'Не задано'
User = get_user_model()


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    pass


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    pass


@admin.register(FamilyDocument)
class FamilyDocumentAdmin(admin.ModelAdmin):
    pass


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
        'role',
        'first_name',
        'last_name',
        'phone',
    )
    list_filter = [
        'role',
    ]


@admin.register(Reports)
class ReportsAdmin(admin.ModelAdmin):
    list_display = ('year', 'file_size_display', 'uploaded_at', 'pdf_link')
    list_filter = ('year',)
    search_fields = (
        'year',
        'pdf_file',
    )
    readonly_fields = (
        'file_size',
        'uploaded_at',
    )

    def file_size_display(self, obj):
        if obj.file_size:
            return f'{obj.file_size // 1024} KB'
        return '-'

    file_size_display.short_description = 'Размер файла'

    def pdf_link(self, obj):
        if obj.pdf_file:
            return format_html(
                '<a href="{}" target="_blank">Просмотреть отчёт</a>', obj.pdf_file.url
            )
        return '-'

    pdf_link.short_description = 'Ссылка на файл'


@admin.register(Requisites)
class RequisitesAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'inn',
        'kpp',
        'ogrn',
        'current_account',
        'bik',
        'executive_director',
        'email',
        'correspondent_account',
        'address',
    )
    list_editable = ('current_account', 'bik', 'correspondent_account', 'address')


@admin.register(Contacts)
class ContactsAdmin(admin.ModelAdmin):
    list_display = (
        'contact_type',
        'label',
        'details',
    )


@admin.register(QuestionBlock)
class QuestionBlockAdmin(admin.ModelAdmin):
    list_display = (
        'label',
        'content',
    )


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'position',
        'photo',
    )


@admin.register(Position)
class PositionAdmin(admin.ModelAdmin):
    list_display = ('name',)


User = get_user_model()


class FamilyImageInline(admin.TabularInline):
    model = FamilyImage
    extra = 0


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


@admin.register(FamilyApplication)
class FamilyApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'district',
        'address',
        'situation',
        'status',
        'registration_date',
        'first_name',
        'last_name',
        'middle_name',
        'phone',
        'email',
        'city',
    )
    ordering = (
        'city',
        'last_name',
    )
    readonly_fields = ('registration_date',)


@admin.register(FamilyImage)
class FamilyImageAdmin(admin.ModelAdmin):
    ordering = ('order',)


@admin.register(FamilyProject)
class FamilyProjectAdmin(admin.ModelAdmin):
    list_display = (
        'family',
        'total_amount',
        'current_amount',
        'header',
        'created_at',
        'updated_at',
        'is_closed',
        'is_successful',
    )
    ordering = [
        'family',
    ]
    readonly_fields = [
        'created_at',
        'updated_at',
    ]


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('name', 'thumbnail_preview')
    fields = ('name', 'original_image', 'thumbnail_preview')
    readonly_fields = ('thumbnail_preview',)

    def thumbnail_preview(self, obj):
        if obj.thumbnail:
            return format_html('<img src="{}"/>', obj.thumbnail.url)
        return 'No image'


@admin.register(FrequentQuestion)
class FrequentQuestionAdmin(admin.ModelAdmin):
    list_display = ('question', 'answer')


@admin.register(AboutText)
class AboutTextAdmin(admin.ModelAdmin):
    ordering = ('id',)


@admin.register(AboutImage)
class AboutImageAdmin(admin.ModelAdmin):
    ordering = ('image', 'uploaded_at', 'image_size')
    readonly_fields = ('uploaded_at', 'image_size')


@admin.register(VolunteerApplication)
class VolunteerApplicationAdmin(admin.ModelAdmin):
    list_display = (
        'birth_date',
        'avatar',
        'work',
        'previous_org',
        'experience',
        'is_in_work',
        'application_date',
        'updated_at',
        'first_name',
        'last_name',
        'middle_name',
        'phone',
        'email',
        'city',
    )
    ordering = (
        'city',
        'last_name',
    )
    readonly_fields = ('application_date',)


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'image',
        'created_at',
    )
    readonly_fields = ('created_at', 'link')
