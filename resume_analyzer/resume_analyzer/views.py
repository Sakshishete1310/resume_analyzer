from django.contrib.auth import login, get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.db.models import Avg
from django.shortcuts import render, redirect
from django.urls import reverse

from analysis.models import ResumeAnalysis
from jobs.models import Job
from resumes.models import Resume


class RoleLoginView(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True

    def post(self, request, *args, **kwargs):
        """If the username does not exist yet, create it, then log in as usual."""
        User = get_user_model()
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if username and len(password) >= 6 and not User.objects.filter(username=username).exists():
            try:
                User._meta.get_field('username').run_validators(username)
                User.objects.create_user(username=username, password=password)
            except Exception:
                pass  # invalid username, so normal login will show the error

        return super().post(request, *args, **kwargs)

    def get_success_url(self):
        return self.get_redirect_url() or reverse('dashboard')


def signup(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()

    return render(request, 'signup.html', {'form': form})


def dashboard(request):
    """Front page. Open to everyone: visitors, users and admins."""

    total_resumes = Resume.objects.count()
    total_jobs = Job.objects.count()

    avg_score = ResumeAnalysis.objects.aggregate(
        Avg('match_score')
    )['match_score__avg']

    if avg_score is None:
        avg_score = 0

    recent_analyses = ResumeAnalysis.objects.select_related(
        'resume'
    ).order_by('-analyzed_at')[:5]

    context = {
        'total_resumes': total_resumes,
        'total_jobs': total_jobs,
        'avg_score': round(avg_score, 2),
        'recent_analyses': recent_analyses,
    }

    return render(request, 'dashboard.html', context)