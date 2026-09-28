from django.core.validators import MinLengthValidator
from django.db import models

class Classe(models.Model):
    nom = models.CharField(max_length=50, validators=[MinLengthValidator(2)])
    niveau = models.CharField(max_length=20, validators=[MinLengthValidator(2)])

    class Meta:
        ordering = ['niveau', 'nom']
        constraints = [
            models.UniqueConstraint(fields=['nom', 'niveau'], name='unique_classe_nom_niveau'),
        ]

    def __str__(self):
        return f"{self.nom} - {self.niveau}"


class Etudiant(models.Model):
    nom = models.CharField(max_length=50, validators=[MinLengthValidator(2)])
    prenom = models.CharField(max_length=50, validators=[MinLengthValidator(2)])
    matricule = models.CharField(max_length=20, unique=True)
    email = models.EmailField()
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE)

    class Meta:
        ordering = ['nom', 'prenom']

    def __str__(self):
        return f"{self.nom} {self.prenom}"