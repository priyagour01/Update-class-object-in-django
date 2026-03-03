from django.shortcuts import render
from django.http import HttpResponse
from .models import Student

# Create your views here.

def student_list(req):
    students = Student.objects.all()
    output = ""
    for s in students:
        output += f"{s.name} - {s.age} <br>"
    return HttpResponse(output)    
