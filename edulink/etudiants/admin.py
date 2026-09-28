from django.contrib import admin
from .models import Classe, Etudiant

@admin.register(Classe)
class ClasseAdmin(admin.ModelAdmin):
    list_display = ('nom', 'niveau')
    search_fields = ('nom', 'niveau')

@admin.register(Etudiant)
class EtudiantAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'matricule', 'classe', 'email')
    list_filter = ('classe',)
    search_fields = ('nom', 'prenom', 'matricule', 'email')
