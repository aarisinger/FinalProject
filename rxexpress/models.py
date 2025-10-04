from django.db import models
from django.contrib import admin


# Create your models here.
class Patient(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    date_of_birth = models.DateField()
    patientid = models.CharField(max_length=50, unique=True)
    last_appointment = models.DateField(null=True, blank=True)
    last_fill_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.patientid} {self.first_name} {self.last_name}"

class Prescription(models.Model):
   medication_ID = models.CharField(max_length=50, unique=True)
   medication_name = models.CharField(max_length=100)
   dosage = models.CharField(max_length=100)

   def __str__(self):
       return f"{self.medication_ID} {self.medication_name} {self.dosage}"