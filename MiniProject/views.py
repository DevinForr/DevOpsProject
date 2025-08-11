from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.template import loader
from django import forms
from django.http import JsonResponse
from .forms import StudentForm
from . import database_functions as db_functions
import json


def login(request):
    print("login\n")
    return render(request, 'login.html')

def student_home(request):
    print("student home\n")
    return render(request, 'student_home.html')

def instructor_home(request):
    print("instructor home\n")
    return render(request, 'instructor_home.html')

def instructor_block(request):
    db_functions.enroll_instructor(request)
    return render(request, 'instructor_block.html')

def enrollment(request):
    blocks = db_functions.enroll_student(request)
    return render(request, 'enrollment.html', {"blocks": blocks})

def confirm_enrollment(request):

    return render(request, 'confirm_enrollment.html')

def confirm_creation(request):
    return render(request, 'confirm_creation.html')

def create_block(request):
    db_functions.create_block(request)
    return redirect("instructor_block")

def add_course_to_block(request):
    return db_functions.add_course_to_block(request)



    

        