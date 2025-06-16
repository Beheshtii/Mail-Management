from django.db import models
from Account.models import Employee

# Create your models here.

class Department(models.Model):
    title = models.CharField(max_length=100)
    url_title = models.CharField(max_length=100)

    class Meta:
        db_table = 'department'

    def __str__(self):
        return self.title

class Letter(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    sender = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name='sender')
    receiver = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='receiver')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    attachment = models.FileField(upload_to='attachments/%Y/%m/%d', blank=True, null=True)

    class Meta:
        db_table = 'letter'

    def __str__(self):
        return self.title