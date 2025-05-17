from django.contrib import admin
from django.contrib.auth import get_user_model

from .models import (
    FamilyCard,
    Reports,
    Requisites,
    Contacts,
    QuestionBlock,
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
    list_display = ('contact_type', 'label', 'details',)


@admin.register(QuestionBlock)
class QuestionBlockAdmin(admin.ModelAdmin):
    list_display = ('label', 'content',)


User = get_user_model()

admin.site.register(FamilyCard)

admin.site.empty_value_display = 'Не задано'
