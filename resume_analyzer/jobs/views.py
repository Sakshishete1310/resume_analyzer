from django.shortcuts import render, redirect
from .models import Job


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

        return redirect('list_jobs')

    return render(
        request,
        'jobs/add_job.html'
    )


def job_list(request):

    jobs = Job.objects.all()

    resume_id = request.GET.get('resume_id')

    return render(
        request,
        'jobs/list_jobs.html',
        {
            'jobs': jobs,
            'resume_id': resume_id
        }
    )