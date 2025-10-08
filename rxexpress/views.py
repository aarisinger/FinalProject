from django.shortcuts import render
from .models import Patient, Prescription
from .forms import PatientField, PrescriptionField
from django.shortcuts import render
from django.http import HttpResponse
from .forms import ExcelQueryForm
import os
from django.conf import settings



# Create your views here.
def index(request):
    sentence = 'Welcome to RxExpress Refill Tracker!'
    return render(request, 'index.html', {'sentence': sentence})

def PatientField(request):
    PatientField = PatientField()
    if request.method == "Patient":
        PatientField = PatientField(request.Patient)

def PrescriptionField(request):
    PrescriptionField = PrescriptionField()
    if request.method == "Prescription":
        PrescriptionField = PrescriptionField(request.Prescription)

def dashboard(request):
        return render(request, 'rxexpress/dashboard.html')

def login(request):
    return render(request, 'rxexpress/accounts/login.html')

def signup(request):
     return render(request,'rxexpress/accounts/signup.html' )
    
