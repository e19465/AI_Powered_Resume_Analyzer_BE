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


class AnalyzeResumeRequestSerializer(serializers.Serializer):
    job_description = serializers.CharField(
        required=True,
        allow_blank=False,
        help_text="The job description text to analyze against"
    )
    title = serializers.CharField(
        required=True,
        allow_blank=False,
        help_text="A title for this analysis"
    )
    resumes = serializers.ListField(
        child=serializers.FileField(
            allow_empty_file=False,
            use_url=False,
            help_text="PDF or DOCX resume files"
        ),
        required=True,
        min_length=1,
        max_length=10,
        help_text="1-10 resume files to analyze"
    )