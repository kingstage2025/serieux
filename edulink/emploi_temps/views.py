from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Cours


@login_required
def timetable(request):
    courses = Cours.objects.select_related('classe', 'matiere')
    return render(request, 'emploi_temps/timetable.html', {'courses': courses})
