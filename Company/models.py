from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone
import jdatetime
from django.utils.text import slugify


class Department(models.Model):
    title = models.CharField(max_length=100, unique=True, verbose_name='عنوان دپارتمان')
    url_title = models.SlugField(max_length=100, verbose_name='عنوان در URL', unique=True,  allow_unicode=True, blank=True)

    class Meta:
        db_table = 'department'
        verbose_name = 'دپارتمان'
        verbose_name_plural = 'دپارتمان‌ها'

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.url_title:
            self.url_title = slugify(self.title, allow_unicode=True)

        original_slug = self.url_title
        counter = 1
        while Department.objects.filter(url_title=self.url_title).exclude(pk=self.pk).exists():
            self.url_title = f"{original_slug}-{counter}"
            counter += 1

        super().save(*args, **kwargs)


class EmployeeManager(BaseUserManager):
    def create_user(self, username, password=None, **extra_fields):
        if not username:
            raise ValueError('The Username must be set')

        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault('is_administrator', True)
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_administrator') is not True:
            raise ValueError('Superuser must have is_administrator=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(username, password, **extra_fields)

class Employee(AbstractBaseUser, PermissionsMixin):
    username = models.CharField(
        max_length=150,
        unique=True,
        verbose_name='نام کاربری'
    )
    phone_number = models.CharField(
        max_length=11,
        unique=True,
        null=True,
        blank=True,
        verbose_name='شماره تلفن'
    )
    first_name = models.CharField(
        max_length=30,
        blank=True,
        verbose_name='نام'
    )
    last_name = models.CharField(
        max_length=150,
        blank=True,
        verbose_name='نام خانوادگی'
    )
    is_administrator = models.BooleanField(
        default=False,
        verbose_name='مدیر سیستم'
    )
    is_staff = models.BooleanField(
        default=False,
        verbose_name='دسترسی ادمین'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='فعال'
    )
    date_joined = models.DateTimeField(
        default=timezone.now,
        verbose_name='تاریخ عضویت'
    )

    department = models.ForeignKey(
        to='Department',
        on_delete=models.SET_NULL,
        related_name='employees',
        null=True,
        blank=True,
        verbose_name='دپارتمان'
    )
    avatar = models.ImageField(
        upload_to='images/avatar',
        null=True,
        blank=True,
        verbose_name='تصویر پروفایل'
    )
    about_me = models.TextField(
        null=True,
        blank=True,
        verbose_name='درباره من'
    )
    address = models.TextField(
        null=True,
        blank=True,
        verbose_name='آدرس'
    )

    objects = EmployeeManager()

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = []

    class Meta:
        db_table = 'employee'
        verbose_name = 'کارمند'
        verbose_name_plural = 'کارمندان'

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.username})"

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_short_name(self):
        return self.first_name

    # For Django admin compatibility
    def has_perm(self, perm, obj=None):
        return self.is_administrator

    def has_module_perms(self, app_label):
        return self.is_administrator

class Letter(models.Model):
    letter_id = models.CharField(max_length=14, blank=True)
    title = models.CharField(max_length=100, verbose_name='عنوان نامه')
    content = models.TextField(verbose_name='محتوای نامه')
    sender = models.ForeignKey(
        to='Employee',
        on_delete=models.CASCADE,
        related_name='sent_letters',
        verbose_name='فرستنده'
    )
    receiver = models.ForeignKey(
        to='Department',
        on_delete=models.CASCADE,
        related_name='received_letters',
        verbose_name='گیرنده'
    )
    priority = models.IntegerField(default=1, verbose_name='اولویت')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='تاریخ بروزرسانی')
    attachment = models.FileField(
        upload_to='images/attachments/%Y/%m/%d',
        blank=True,
        null=True,
        verbose_name='فایل پیوست'
    )

    class Meta:
        db_table = 'letter'
        verbose_name = 'نامه'
        verbose_name_plural = 'نامه‌ها'
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.letter_id:
            jalali_datetime = jdatetime.datetime.fromgregorian(datetime=timezone.now())
            self.letter_id = jalali_datetime.strftime('%Y%m%d%H%M%S')
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title