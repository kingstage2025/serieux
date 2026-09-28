from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render

from .forms import FrenchAuthenticationForm


class FrenchLoginView(LoginView):
    template_name = 'registration/login.html'
    authentication_form = FrenchAuthenticationForm


class FrenchLogoutView(LogoutView):
    pass


@login_required
def dashboard(request):
    return render(request, 'dashboard.html')
