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
    FrequentQuestion,
)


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


@admin.register(FrequentQuestion)
class FrequentQuestionAdmin(admin.ModelAdmin):
    list_display = ('question', 'answer')
