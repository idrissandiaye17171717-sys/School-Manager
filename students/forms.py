import re

from django import forms

from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = [
            "first_name",
            "last_name",
            "email",
            "classe",
            "phone",
            "birth_date",
            "active",
        ]
        widgets = {
            "birth_date": forms.DateInput(
                attrs={"type": "date"},
                format="%Y-%m-%d",
            ),
        }

    def clean_phone(self):
        phone = self.cleaned_data.get("phone", "")
        if phone and (not re.fullmatch(r"\d{9}", phone)):
            raise forms.ValidationError(
                "Le numéro de téléphone doit contenir exactement 9 chiffres."
            )
        return phone
