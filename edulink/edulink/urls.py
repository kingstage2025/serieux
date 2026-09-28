"""
URL configuration for edulink project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from comptes.views import FrenchLoginView, FrenchLogoutView, dashboard
from emploi_temps.views import timetable
from etudiants.views import student_list
from notes.views import grade_list

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', dashboard, name='dashboard'),
    path('connexion/', FrenchLoginView.as_view(), name='login'),
    path('deconnexion/', FrenchLogoutView.as_view(), name='logout'),
    path('etudiants/', student_list, name='student-list'),
    path('notes/', grade_list, name='grade-list'),
    path('emploi-du-temps/', timetable, name='timetable'),
]
