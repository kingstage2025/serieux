from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AuthenticationViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='admin', password='strong-password-123')

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('dashboard'))
        self.assertRedirects(response, '/connexion/?next=/')

    def test_dashboard_is_available_after_login(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse('dashboard'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Bienvenue')

    def test_authenticated_navigation_views_render(self):
        self.client.force_login(self.user)
        for route_name, heading in (
            ('student-list', 'Étudiants'),
            ('grade-list', 'Notes'),
            ('timetable', 'Emploi du temps'),
        ):
            with self.subTest(route_name=route_name):
                response = self.client.get(reverse(route_name))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, heading)
