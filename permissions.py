from functools import wraps

from django.contrib import messages
from django.contrib.auth.views import redirect_to_login
from django.shortcuts import redirect


def is_admin(user):
    return user.is_authenticated and user.is_staff


def admin_required(view_func):
    """Only logged-in admins. Others go to login or the Dashboard."""

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())
        if not is_admin(request.user):
            messages.error(request, 'Only admins can open that page.')
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)

    return wrapper


def user_required(view_func):
    """Only logged-in normal users. Admins go to the Dashboard."""

    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect_to_login(request.get_full_path())
        if is_admin(request.user):
            messages.info(request, 'That page is for users. Admins can use Add Job.')
            return redirect('dashboard')
        return view_func(request, *args, **kwargs)

    return wrapper