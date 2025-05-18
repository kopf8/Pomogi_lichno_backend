from django.contrib import admin
from django.contrib.auth import get_user_model
from django.utils.html import format_html

from .models import (
    Contacts,
    Document,
    FamilyCard,
    QuestionBlock,
    Reports,
    Requisites,
    TeamMember,
    Position,
)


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
    list_display = (
        'name',
    )


User = get_user_model()

admin.site.register(FamilyCard)

admin.site.empty_value_display = 'Не задано'


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('name', 'thumbnail_preview')
    fields = ('name', 'original_image', 'thumbnail_preview')
    readonly_fields = ('thumbnail_preview',)

    def thumbnail_preview(self, obj):
        if obj.thumbnail:
            return format_html('<img src="{}"/>', obj.thumbnail.url)
        return 'No image'
