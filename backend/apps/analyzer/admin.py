from django.contrib import admin
from .models import JobDescription, Resume, AnalysisResult, AnalysisTitles
##############################################################################################

@admin.register(JobDescription)
class JobDescriptionAdmin(admin.ModelAdmin):
    readonly_fields = ['id', 'uploaded_at' ]
    fields = [field.name for field in JobDescription._meta.fields]

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    readonly_fields = ['id', 'uploaded_at', 'original_filename']
    fields = [field.name for field in Resume._meta.fields]

@admin.register(AnalysisResult)
class AnalysisResultAdmin(admin.ModelAdmin):
    readonly_fields = ['id', 'analysis', 'analysis_date']  # This makes them visible but not editable
    fields = [field.name for field in AnalysisResult._meta.fields]  # Show all fields

@admin.register(AnalysisTitles)
class AnalysisTitlesAdmin(admin.ModelAdmin):
    readonly_fields = ['id', 'analysis', 'created_at']
    fields = [field.name for field in AnalysisTitles._meta.fields]

