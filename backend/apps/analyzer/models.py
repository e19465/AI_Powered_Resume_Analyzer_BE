import uuid
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()
##############################################################################################


class JobDescription(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"JobDescription {self.uploaded_at}"



class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    file = models.CharField(max_length=500)
    original_filename = models.CharField(max_length=255)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Resume {self.original_filename} - {self.uploaded_at}"



class AnalysisResult(models.Model):
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE)
    job_description = models.ForeignKey(JobDescription, on_delete=models.CASCADE)
    score = models.FloatField()
    strengths = models.JSONField()
    improvements = models.JSONField()
    analysis_date = models.DateTimeField(auto_now_add=True)
    is_best_match = models.BooleanField(default=False)
    analysis = models.UUIDField(default=uuid.uuid4, editable=False, db_index=True)

    def __str__(self):
        return f"AnalysisResult {self.analysis} - Resume {self.resume_id}"
    


class AnalysisTitles(models.Model):
    title = models.CharField(max_length=100)
    analysis = models.UUIDField(default=uuid.uuid4, editable=False, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"AnalysisTitles {self.title} - {self.created_at}"

