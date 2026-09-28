from django import forms
from django.contrib.auth.forms import AuthenticationForm


class FrenchAuthenticationForm(AuthenticationForm):
    username = forms.CharField(label="Nom d'utilisateur")
    password = forms.CharField(label="Mot de passe", widget=forms.PasswordInput)
