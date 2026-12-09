from django.db import models

# Create your models here.
from django.db import models

class Appointment(models.Model):
    patient_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    test_type = models.CharField(max_length=100)
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    notes = models.TextField(blank=True, null=True)

    status = models.CharField(
        max_length=20,
        default="Pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.patient_name

class Register(models.Model):
    fullname = models.CharField(max_length=100)
    username= models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    password1= models.CharField(max_length=15)
    password2 = models.CharField(max_length=15)


    def __str__(self):
        return self.fullname
    
class Report(models.Model):
    patient = models.ForeignKey(
        Register,
        on_delete = models.CASCADE
    )
    test_name = models.CharField(max_length=100)
    result =models.TextField()
    report_date=models.DateField()

    def __str__(self):
        return self.patient.fullname
