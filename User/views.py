from django.shortcuts import render
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.generic import CreateView, ListView
from .models import User, Movie, Genre, WatchlistItem
from django.contrib.auth import get_user_model
from User.models import Movie
from .forms import SignUpForm
import random

User = get_user_model()

def get_next_url(request):
    """
    Where to go after signing up.

    Uses ?next= (or the hidden "next" field) when it points to a page on THIS
    site, e.g. the movie the visitor wanted to review. Anything else, including
    links to other websites, falls back to LOGIN_REDIRECT_URL (the homepage).
    """
    next_url = request.POST.get("next") or request.GET.get("next") or ""
    is_safe = url_has_allowed_host_and_scheme(
        next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    )
    return next_url if is_safe else settings.LOGIN_REDIRECT_URL

class UsersingupView(CreateView):
    form_class = SignUpForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')

class HomeView(ListView):
    template_name = 'home.html'
    model = Movie

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['genres'] = Genre.objects.all()
        context['movies_list'] = Movie.objects.filter(is_featured=True).order_by('-created_at')[:3]  # Get the latest 10 movies
        return context
