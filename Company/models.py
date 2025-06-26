from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone


class Department(models.Model):
    title = models.CharField(max_length=100)
    url_title = models.CharField(max_length=100)

    class Meta:
        db_table = 'department'

    def __str__(self):
        return self.title

class EmployeeManager(BaseUserManager):
    def create_user(self, username, email=None, password=None, **extra_fields):
        if not username:
            raise ValueError('The Username must be set')
        email = self.normalize_email(email)
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')
        return self.create_user(username, email, password, **extra_fields)

class Employee(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(max_length=150, unique=True)
    phone_number = models.CharField(max_length=11, unique=True)
    email = models.EmailField(unique=True, blank=True, null=True)
    first_name = models.CharField(max_length=30, blank=True)
    last_name = models.CharField(max_length=150, blank=True)
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    date_joined = models.DateTimeField(default=timezone.now)

    department = models.ForeignKey(to='Department', on_delete=models.CASCADE, related_name='employees', null=True, blank=True)
    avatar = models.ImageField(upload_to='images/avatar', null=True, blank=True)
    about_me = models.TextField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    objects = EmployeeManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    class Meta:
        db_table = 'employee'

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.username})"

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_short_name(self):
        return self.first_name

class Letter(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    sender = models.ForeignKey(to='Employee', on_delete=models.CASCADE, related_name='sent_letters')
    receiver = models.ForeignKey(to='Department', on_delete=models.CASCADE, related_name='received_letters')
    priority = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    attachment = models.FileField(upload_to='images/attachments/%Y/%m/%d', blank=True, null=True)

    class Meta:
        db_table = 'letter'

    def __str__(self):
        return self.title