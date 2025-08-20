from django.contrib import admin
from .models import CustomRole, CustomUser
# Register your models here.

admin.site.register(CustomRole)
admin.site.register(CustomUser)
