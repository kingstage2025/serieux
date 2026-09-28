from datetime import time
from django.core.exceptions import ValidationError
from django.test import TestCase

from etudiants.models import Classe
from notes.models import Matiere
from .models import Cours


class CoursModelTests(TestCase):
    def test_end_time_must_follow_start_time(self):
        classe = Classe.objects.create(nom='L2', niveau='Université')
        matiere = Matiere.objects.create(nom='Histoire', code='HIS')
        cours = Cours(classe=classe, matiere=matiere, professeur='Mme Durand',
                      jour='lundi', heure_debut=time(10), heure_fin=time(9),
                      salle='B12')
        with self.assertRaises(ValidationError):
            cours.full_clean()
