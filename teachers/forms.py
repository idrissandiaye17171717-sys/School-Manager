from django import forms

from .models import Teacher


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = [
            "first_name",
            "last_name",
            "email",
            "subject",
        ]

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if not email.endswith("@isepat.edu.sn"):
            raise forms.ValidationError(
                "L'adresse email doit appartenir au domaine @isepat.edu.sn."
            )
        return email
