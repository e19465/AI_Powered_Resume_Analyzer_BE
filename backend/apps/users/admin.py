from django.contrib import admin
from .models import UserAccount
##############################################################################################

@admin.register(UserAccount)
class UserAccountAdmin(admin.ModelAdmin):
    readonly_fields = ['id', 'created_at', 'updated_at', 'password']
    fields = [field.name for field in UserAccount._meta.fields]