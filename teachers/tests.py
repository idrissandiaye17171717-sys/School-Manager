from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .models import Teacher


class TeacherCrudTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_superuser(
            username="testadmin",
            email="testadmin@isepat.edu.sn",
            password="TestAdmin2026!",
        )
        self.client.force_login(self.user)

    def test_create_teacher(self):
        response = self.client.post(reverse("teachers:create"), {
            "first_name": "Mamadou",
            "last_name": "Ba",
            "email": "mamadou.ba.test@isepat.edu.sn",
            "subject": "Mathématiques",
        })
        self.assertRedirects(response, reverse("teachers:list"))
        self.assertTrue(
            Teacher.objects.filter(
                email="mamadou.ba.test@isepat.edu.sn"
            ).exists()
        )
