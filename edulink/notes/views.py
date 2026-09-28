from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Note


@login_required
def grade_list(request):
    notes = Note.objects.select_related('etudiant', 'matiere')
    return render(request, 'notes/grade_list.html', {'notes': notes})
