from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Classe, Etudiant


@login_required
def student_list(request):
    students = Etudiant.objects.select_related('classe')
    classes = Classe.objects.all()
    return render(request, 'etudiants/student_list.html', {'students': students, 'classes': classes})
