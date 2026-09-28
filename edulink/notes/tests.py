from django.core.exceptions import ValidationError
from django.test import TestCase

from etudiants.models import Classe, Etudiant
from .models import Matiere, Note


class NoteModelTests(TestCase):
    def setUp(self):
        classe = Classe.objects.create(nom='L1', niveau='Université')
        self.etudiant = Etudiant.objects.create(
            nom='Martin', prenom='Alex', matricule='EDU-2',
            email='alex@example.com', classe=classe,
        )
        self.matiere = Matiere.objects.create(nom='Mathématiques', code='MAT')

    def test_note_must_be_between_zero_and_twenty(self):
        with self.assertRaises(ValidationError):
            Note(etudiant=self.etudiant, matiere=self.matiere, note=20.01).full_clean()

    def test_matiere_code_is_unique(self):
        with self.assertRaises(ValidationError):
            Matiere(nom='Physique', code='MAT').full_clean()
