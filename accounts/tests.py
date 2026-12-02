from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse


class AuthenticationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="enseignant",
            password="Enseignant2026!",
        )

    def test_login_page_is_public(self):
        response = self.client.get(reverse("accounts:login"))
        self.assertEqual(response.status_code, 200)

    def test_wrong_password_shows_error(self):
        response = self.client.post(reverse("accounts:login"), {
            "username": "enseignant",
            "password": "wrong",
        })
        self.assertContains(response, "Identifiants incorrects.")

    def test_logout_requires_post(self):
        self.client.force_login(self.user)
        get_response = self.client.get(reverse("accounts:logout"))
        self.assertEqual(get_response.status_code, 405)

        post_response = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(post_response, reverse("accounts:login"))
