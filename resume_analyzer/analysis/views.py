from django.shortcuts import render, get_object_or_404
from resumes.models import Resume
from jobs.models import Job
from .models import ResumeAnalysis
from .parser import extract_pdf_text
from .skill_extractor import extract_skills
from .suggestions import generate_suggestions
from resume_analyzer.permissions import user_required
@user_required
def analyze_resume(request, resume_id, job_id):

    resume = get_object_or_404(Resume, id=resume_id)
    job = get_object_or_404(Job, id=job_id)

    # Extract PDF text
    resume_text = extract_pdf_text(resume.resume_file.path)

    # Extract resume skills
    resume_skills = extract_skills(resume_text)

    # Job skills
    required_skills = job.get_skills_list()

    print("Resume Skills =", resume_skills)
    print("Required Skills =", required_skills)

    # Missing skills and suggestions
    missing, suggestions = generate_suggestions(
        resume_skills,
        required_skills
    )

    # Match score
    if required_skills:
        match_score = int(
            (
                len(set(resume_skills) & set(required_skills))
                / len(required_skills)
            ) * 100
        )
    else:
        match_score = 0

    # Save analysis
    analysis = ResumeAnalysis.objects.create(
        resume=resume,
        job=job,
        match_score=match_score,
        missing_skills=",".join(missing),
        suggestions=",".join(suggestions)
    )

    print("Saved Analysis =", analysis.id)

    return render(
        request,
        'analysis/result.html',
        {
            "candidate_name": resume.name,
            "skills": resume_skills,
            "missing": missing,
            "suggestions": suggestions,
            "score": match_score
        }
    )

