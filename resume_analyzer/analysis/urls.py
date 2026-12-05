from django.urls import path
from .views import analyze_resume

urlpatterns = [
   path(
        '<int:resume_id>/<int:job_id>/',
        analyze_resume,
        name='analysis_result'
    ),

    
]