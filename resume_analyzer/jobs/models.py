from django.db import models   # 👈 MUST BE FIRST LINE

class Job(models.Model):

    title = models.CharField(max_length=200)
    description = models.TextField()
    skills_required = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def get_skills_list(self):
        return [s.strip().lower() for s in self.skills_required.split(",")]