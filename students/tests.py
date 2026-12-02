from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from .forms import StudentForm
from .models import Student


class StudentCrudTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_superuser(
            username="testadmin",
            email="testadmin@isepat.edu.sn",
            password="TestAdmin2026!",
        )
        self.client.force_login(self.user)
        self.student = Student.objects.create(
            first_name="Awa",
            last_name="Diop",
            email="awa.diop@lycee-excellence.sn",
            classe="L1",
            phone="771234567",
            active=True,
        )

    def test_duplicate_email_is_invalid(self):
        form = StudentForm(data={
            "first_name": "Awa",
            "last_name": "Diop",
            "email": "awa.diop@lycee-excellence.sn",
            "classe": "L1",
            "phone": "771234567",
            "active": True,
        })
        self.assertFalse(form.is_valid())
        self.assertIn("email", form.errors)

    def test_phone_must_have_exactly_nine_digits(self):
        form = StudentForm(data={
            "first_name": "Awa",
            "last_name": "Diop",
            "email": "awa2.diop@lycee-excellence.sn",
            "classe": "L1",
            "phone": "123",
            "active": True,
        })
        self.assertFalse(form.is_valid())
        self.assertIn("phone", form.errors)

    def test_create_student(self):
        response = self.client.post(reverse("students:create"), {
            "first_name": "Aminata",
            "last_name": "Faye",
            "email": "aminata.faye@lycee-excellence.sn",
            "classe": "L1",
            "phone": "779876543",
            "active": "on",
        })
        student = Student.objects.get(email="aminata.faye@lycee-excellence.sn")
        self.assertRedirects(
            response,
            reverse("students:detail", args=[student.id]),
        )

    def test_edit_student(self):
        response = self.client.post(
            reverse("students:update", args=[self.student.id]),
            {
                "first_name": "Awa",
                "last_name": "Diop",
                "email": "awa.diop@lycee-excellence.sn",
                "classe": "L2",
                "phone": "778899001",
                "active": "on",
            },
        )
        self.student.refresh_from_db()
        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.student.classe, "L2")

    def test_delete_student_uses_post(self):
        get_response = self.client.get(
            reverse("students:delete", args=[self.student.id])
        )
        self.assertEqual(get_response.status_code, 200)

        post_response = self.client.post(
            reverse("students:delete", args=[self.student.id])
        )
        self.assertRedirects(post_response, reverse("students:list"))
        self.assertFalse(Student.objects.filter(id=self.student.id).exists())
