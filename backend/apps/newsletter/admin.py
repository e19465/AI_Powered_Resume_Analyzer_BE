from django.contrib import admin
from .models import NewsLetter
##############################################################################################

@admin.register(NewsLetter)
class NewsLetterAdmin(admin.ModelAdmin):
    readonly_fields = ['id', 'created_at', 'token']
    fields = [field.name for field in NewsLetter._meta.fields]
