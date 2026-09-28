from django.db import models
from etudiants.models import Classe
from notes.models import Matiere

class Cours(models.Model):
    JOURS = [
        ('lundi', 'Lundi'), ('mardi', 'Mardi'), ('mercredi', 'Mercredi'),
        ('jeudi', 'Jeudi'), ('vendredi', 'Vendredi'), ('samedi', 'Samedi'),
    ]
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE)
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE)
    professeur = models.CharField(max_length=100)  # Pour débuter, on peut juste mettre un nom
    jour = models.CharField(max_length=20, choices=JOURS)
    heure_debut = models.TimeField()
    heure_fin = models.TimeField()
    salle = models.CharField(max_length=50)

    class Meta:
        ordering = ['classe', 'jour', 'heure_debut']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(heure_fin__gt=models.F('heure_debut')),
                name='cours_heure_fin_apres_debut',
            ),
        ]

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.heure_debut and self.heure_fin and self.heure_fin <= self.heure_debut:
            raise ValidationError({'heure_fin': 'La fin doit être après le début du cours.'})

    def __str__(self):
        return f"{self.classe} - {self.matiere} ({self.jour} {self.heure_debut}-{self.heure_fin})"