from django.contrib import messages
from django.shortcuts import render, redirect

from resume_analyzer.permissions import admin_required, user_required

from .models import Job


@admin_required
def add_job(request):

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        skills = request.POST.get('skills')

        Job.objects.create(
            title=title,
            description=description,
            skills_required=skills
        )

        messages.success(request, 'Job saved successfully.')
        return redirect('add_job')

    return render(request, 'jobs/add_job.html')


@user_required
def job_list(request):

    jobs = Job.objects.all()
    resume_id = request.GET.get('resume_id')

    return render(
        request,
        'jobs/list_jobs.html',
        {'jobs': jobs, 'resume_id': resume_id}
    )