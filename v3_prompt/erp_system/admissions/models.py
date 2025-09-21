
from django.db import models
from accounts.models import VGPUser

class Student(models.Model):
    user = models.OneToOneField(VGPUser, on_delete=models.CASCADE, related_name="student_profile")
    admission_id = models.CharField(max_length=20, unique=True)
    course = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    admission_date = models.DateField(auto_now_add=True)
    dob = models.DateField(null=True, blank=True)
    documents = models.FileField(upload_to="documents/", blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.course}"

# Create your models here.
