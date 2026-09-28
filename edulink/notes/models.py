from django.core.validators import MaxValueValidator, MinValueValidator, MinLengthValidator
from django.db import models

class Matiere(models.Model):
    nom = models.CharField(max_length=50, validators=[MinLengthValidator(2)])
    code = models.CharField(max_length=10, unique=True, validators=[MinLengthValidator(2)])

    class Meta:
        ordering = ['nom']

    def __str__(self):
        return f"{self.nom} ({self.code})"

class Note(models.Model):
    etudiant = models.ForeignKey('etudiants.Etudiant', on_delete=models.CASCADE)
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE)
    note = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(20)],
    )
    date = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-date', 'etudiant']
        constraints = [
            models.UniqueConstraint(
                fields=['etudiant', 'matiere', 'date'],
                name='unique_note_etudiant_matiere_date',
            ),
        ]

    def __str__(self):
        return f"{self.etudiant} - {self.matiere} : {self.note}"