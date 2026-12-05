from django.shortcuts import render, redirect
from .models import Resume

def upload_resume(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        resume_file = request.FILES.get('resume_file')

        resume = Resume.objects.create(
            name=name,
            email=email,
            phone=phone,
            resume_file=resume_file
        )

        return redirect(f'/jobs/?resume_id={resume.id}')

    return render(request, 'resumes/upload.html')