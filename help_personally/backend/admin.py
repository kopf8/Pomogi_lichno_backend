from django.contrib import admin
from django.contrib.auth import get_user_model
from django.utils.html import format_html

from backend.constants import (
    DOCUMENT_PREVIEW_IMAGE_MAX_HEIGHT,
    DOCUMENT_PREVIEW_IMAGE_MAX_WIDTH,
)
from .models import Document, FamilyCard, Reports, Requisites, FrequentQuestion


@admin.register(Reports)
class ReportsAdmin(admin.ModelAdmin):
    list_display = ('year', 'pdf_file')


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


User = get_user_model()

admin.site.register(FamilyCard)

admin.site.empty_value_display = 'Не задано'


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('name', 'preview')
    readonly_fields = ('preview',)

    def preview(self, obj):
        if obj.image:
            image = obj.image.thumbnail[
                f'{DOCUMENT_PREVIEW_IMAGE_MAX_WIDTH}x{DOCUMENT_PREVIEW_IMAGE_MAX_HEIGHT}'
            ].url
            return format_html('<img src="{}"/>', image)
        return 'No image'


@admin.register(FrequentQuestion)
class FrequentQuestionAdmin(admin.ModelAdmin):
    list_display = ('question', 'answer')
