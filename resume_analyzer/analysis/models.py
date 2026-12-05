from django.db import models
from resumes.models import Resume
from jobs.models import Job

class ResumeAnalysis(models.Model):

    resume = models.ForeignKey(
        Resume,
        on_delete=models.CASCADE
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE
    )

    match_score = models.FloatField()

    missing_skills = models.TextField()

    suggestions = models.TextField()

    analyzed_at = models.DateTimeField(
        auto_now_add=True
    )

