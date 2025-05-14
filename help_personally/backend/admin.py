from django.contrib import admin
from django.contrib.auth import get_user_model

from .models import FamilyCard, Reports, Requisites, Contacts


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
    list_display = ('phone', 'email', 'telegram', 'youtube', 'vk', 'ok')


User = get_user_model()

admin.site.register(FamilyCard)

admin.site.empty_value_display = 'Не задано'
