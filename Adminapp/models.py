from django.db import models

# Create your models here.
from django.db import models

class DonorDb(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(null=True, blank=True)
    phone = models.CharField(max_length=15)
    age = models.IntegerField()
    blood_group = models.CharField(max_length=5)
    gender = models.CharField(max_length=10)
    district = models.CharField(max_length=100, null=True, blank=True)
    availability = models.CharField(max_length=20, default='Available')
    image = models.ImageField(upload_to='donors', null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.name


class BloodRequestDb(models.Model):
    username = models.CharField(max_length=100, null=True, blank=True)  # logged in user
    patient_name = models.CharField(max_length=100, null=True, blank=True)
    contact = models.CharField(max_length=20, null=True, blank=True)
    blood_group = models.CharField(max_length=10, null=True, blank=True)
    units = models.IntegerField(null=True, blank=True)
    hospital = models.CharField(max_length=200, null=True, blank=True)
    district = models.CharField(max_length=100, null=True, blank=True)
    request_type = models.CharField(max_length=20, null=True, blank=True)
    reason = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=20, default='Pending')  # Pending / Approved / Fulfilled

    def __str__(self):
        return self.patient_name or "Request"
