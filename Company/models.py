from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class Department(models.Model):
    title = models.CharField(max_length=100)
    url_title = models.CharField(max_length=100)

    class Meta:
        db_table = 'department'

    def __str__(self):
        return self.title

class Employee(AbstractUser):
    department = models.ForeignKey(to='Department', on_delete=models.CASCADE, related_name='employees', null=True, blank=True)
    avatar = models.ImageField(upload_to='images/avatar', null=True, blank=True)
    about_me = models.TextField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'employee'

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.username})"

class Letter(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    sender = models.ForeignKey(to='Employee', on_delete=models.CASCADE, related_name='sent_letters')
    receiver = models.ForeignKey(to='Department', on_delete=models.CASCADE, related_name='received_letters')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    attachment = models.FileField(upload_to='images/attachments/%Y/%m/%d', blank=True, null=True)

    class Meta:
        db_table = 'letter'

    def __str__(self):
        return self.title