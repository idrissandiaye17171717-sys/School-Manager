from django.test import TestCase
from django.urls import reverse

from .models import Teacher


class TeacherCrudTests(TestCase):
    def test_create_teacher(self):
        response = self.client.post(reverse("teachers:create"), {
            "first_name": "Mamadou",
            "last_name": "Ba",
            "email": "mamadou.ba.test@lycee-excellence.sn",
            "subject": "Mathématiques",
        })
        self.assertRedirects(response, reverse("teachers:list"))
        self.assertTrue(
            Teacher.objects.filter(
                email="mamadou.ba.test@lycee-excellence.sn"
            ).exists()
        )
