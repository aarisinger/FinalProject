from django.shortcuts import render
from .models import Patient, Prescription
from .forms import PatientField, PrescriptionField
from django.shortcuts import render
from django.http import HttpResponse
import pandas as pd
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
    
def excel_query_view(request):
     form = ExcelQueryForm(request.GET or None)
     results = None
     excel_path = os.path.join(settings.BASE_DIR, 'rxexpress/Patient_Database.xlsx')

     df=pd.read_excel(excel_path)

     if form.is_valid():
          first_name = form.cleaned_data.get('First Name')
          last_name = form.cleaned_data.get('Last Name')
          rx_name = form.cleaned_data.get('Rx Name')
          rx_dosage = form.cleaned_data.get('Rx Dosage')
          refill_date_display = form.cleaned_data.get('Refill Date Verification')
          appointment_date_display = form.cleaned_data.get("Appointment Date Verification")

          if first_name:
               df = df[df['First Name'].str.contains(first_name, case=False, na=False)]
          if last_name:
               df = df[df['Last Name'].str.contains(last_name, case=False, na=False)]
          if rx_name:
               df = df[df['Rx Name'].str.contains(rx_name, case=False, na=False)]
          if rx_dosage:
               df = df[df['Rx Dosage'].str.contains(rx_dosage, case=False, na=False)]
          if refill_date_display:
               df = df[df['Refill Date Verification'].str.contains(refill_date_display, case=False, na=False)]
          if appointment_date_display:
               df = df[df['Appointment Date Verification'].str.contains(appointment_date_display, case=False, na=False)]
          
          results = df.to_dict('records')
     return render (request, 'excel_query.html', {'form':form, 'results':results})