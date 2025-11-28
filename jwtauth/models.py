from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class Employee(AbstractUser):
    department=models.CharField(max_length=50)
    salary=models.IntegerField(default='00')
    image=models.ImageField(upload_to='employimage/',null=True)