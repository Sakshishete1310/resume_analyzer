from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from .views import dashboard, RoleLoginView, signup

urlpatterns = [

    path('', dashboard, name='dashboard'),

    path('login/', RoleLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('signup/', signup, name='signup'),

    path('admin/', admin.site.urls),

    path('resume/', include('resumes.urls')),
    path('jobs/', include('jobs.urls')),
    path('analysis/', include('analysis.urls')),
    path('api/', include('api.urls')),
]

urlpatterns += static(
    settings.MEDIA_URL,
    document_root=settings.MEDIA_ROOT
)