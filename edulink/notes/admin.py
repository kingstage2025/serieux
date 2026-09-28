from django.contrib import admin
from .models import Matiere, Note

@admin.register(Matiere)
class MatiereAdmin(admin.ModelAdmin):
    list_display = ('nom', 'code')
    search_fields = ('nom', 'code')

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('etudiant', 'matiere', 'note', 'date')
    list_filter = ('matiere', 'date')
    search_fields = ('etudiant__nom', 'etudiant__prenom', 'etudiant__matricule')
