from django.contrib import admin
from .models import UsedLoginToken , UserDetail
admin.site.register(UserDetail)
admin.site.register(UsedLoginToken)
# Register your models here.
