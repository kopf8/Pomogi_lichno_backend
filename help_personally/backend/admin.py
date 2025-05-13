from django.contrib import admin
from django.contrib.auth import get_user_model

from .models import FamilyCard


User = get_user_model()

admin.site.register(FamilyCard)

admin.site.empty_value_display = 'Не задано'
