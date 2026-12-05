from django.urls import path
from .views import add_job, job_list

urlpatterns = [

    path(
        'add/',
        add_job,
        name='add_job'
    ),

  path(
        '',
        job_list,
        name='list_jobs'
    ),

]

