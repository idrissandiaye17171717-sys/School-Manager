from django.shortcuts import render
from .models import Teacher


def teacher_list(request):
    return render(
        request,
        "teachers/teacher_list.html",
        {"teachers": Teacher.objects.all()},
    )
