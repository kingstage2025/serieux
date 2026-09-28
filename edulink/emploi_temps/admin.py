from django.contrib import admin
from .models import Cours

@admin.register(Cours)
class CoursAdmin(admin.ModelAdmin):
    list_display = ('classe', 'matiere', 'jour', 'heure_debut', 'heure_fin', 'salle')
    list_filter = ('jour', 'classe')
