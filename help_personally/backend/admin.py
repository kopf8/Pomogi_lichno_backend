from django.contrib import admin
from django.contrib.auth import get_user_model

from .models import Family


User = get_user_model()

admin.site.register(Family)

admin.site.empty_value_display = 'Не задано'