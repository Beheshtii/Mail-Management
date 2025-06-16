from django.db import models
from django.contrib.auth.models import AbstractUser, AbstractBaseUser
from Company.models import Department
# Create your models here.

class Employee(AbstractBaseUser):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    username = models.CharField(max_length=100, unique=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='employees')
    is_administrator = models.BooleanField(default=False)

    class Meta:
        db_table = 'employee'

    def __str__(self):
        return f"{self.first_name} {self.last_name} ( {self.username}) )"