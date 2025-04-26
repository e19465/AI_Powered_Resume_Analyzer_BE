from rest_framework import serializers
from .models import JobDescription, Resume, AnalysisResult
##############################################################################################

class JobDescriptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobDescription
        fields = ['id', 'user', 'text', 'uploaded_at']
        read_only_fields = ['id', 'uploaded_at']


class ResumeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = ['id', 'user', 'file', 'original_filename', 'uploaded_at']
        read_only_fields = ['id', 'uploaded_at']


class AnalysisResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = AnalysisResult
        fields = [
            'id',
            'resume',
            'job_description',
            'score',
            'strengths',
            'improvements',
            'analysis_date',
            'is_best_match',
            'analysis'
        ]
        read_only_fields = ['id', 'analysis_date', 'analysis']
