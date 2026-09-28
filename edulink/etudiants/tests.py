from django.core.exceptions import ValidationError
from django.test import TestCase

from .models import Classe, Etudiant


class EtudiantModelTests(TestCase):
    def test_matricule_is_unique(self):
        classe = Classe.objects.create(nom='Terminale A', niveau='Lycée')
        Etudiant.objects.create(nom='Doe', prenom='Jane', matricule='EDU-1',
                                email='jane@example.com', classe=classe)
        with self.assertRaises(ValidationError):
            duplicate = Etudiant(nom='Doe', prenom='John', matricule='EDU-1',
                                  email='john@example.com', classe=classe)
            duplicate.full_clean()

    def test_classe_name_and_level_are_unique(self):
        Classe.objects.create(nom='Seconde A', niveau='Lycée')
        with self.assertRaises(ValidationError):
            duplicate = Classe(nom='Seconde A', niveau='Lycée')
            duplicate.full_clean()
