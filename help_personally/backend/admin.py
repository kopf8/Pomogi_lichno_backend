from django.contrib import admin

from models.reports import Reports
from models.requisites import Requisites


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
        'address'
    )
    list_editable = ('current_account', 'bik', 'correspondent_account', 'address')

