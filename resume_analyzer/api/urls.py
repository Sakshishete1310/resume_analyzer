from django.urls import path
from .views import ResumeListAPI

urlpatterns = [
    path('resumes/', ResumeListAPI.as_view(), name='api_resumes'),
]