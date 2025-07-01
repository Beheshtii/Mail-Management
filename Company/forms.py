from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from .models import *
import os

def validate_image_file(value):
    if value:
        valid_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp']
        ext = os.path.splitext(value.name)[1].lower()
        if ext not in valid_extensions:
            raise ValidationError('فقط فایل‌های تصویری مجاز هستند')

class SubmitLetterForm(forms.Form):
    PRIORITY_CHOICES = (
        (1, 'کم'),
        (2, 'متوسط'),
        (3, 'زیاد')
    )

    DEPARTMENT_CHOICES = []

    for dept in Department.objects.all():
        DEPARTMENT_CHOICES.append((dept.url_title, dept.title))

    title = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'عنوان را وارد کنید'
        }),
        label='عنوان'
    )

    priority = forms.ChoiceField(
        choices=PRIORITY_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-select'
        }),
        label='میزان اهمیت'
    )

    department = forms.ChoiceField(
        choices=DEPARTMENT_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-select'
        }),
        label='بخش مورد نظر'
    )

    content = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'توضیحات خود را وارد کنید...',
            'rows': 5
        }),
        label='توضیحات'
    )

    attachment = forms.FileField(
        required=False,
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': 'image/*'
        }),
        label='آپلود عکس',
        validators=[validate_image_file]
    )

class ProfileModelForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ('username', 'phone_number', 'first_name', 'last_name', 'avatar', 'address', 'about_me')

        labels = {
            'phone_number': 'شماره تلفن',
            'first_name': 'نام',
            'last_name': 'نام خانوادگی',
            'avatar': 'تصویر پروفایل',
            'address': 'آدرس',
            'about_me': 'درباره من',
        }

    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control ltr-input',
            'placeholder': 'نام کاربری',
        }),
        label='نام کاربری',
        required=True,
        validators=[
            RegexValidator(
                r'^[a-zA-Z][a-zA-Z0-9_]{4,}$',
                message='فقط حروف انگلیسی و اعداد مجاز هستند و باید بیشتر از 5 کاراکتر باشد'
            )
        ]
    )

    phone_number = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'شماره همراه'
        }),
        label='شماره تلفن',
        required=True,
        validators=[
            RegexValidator(
                r'^09\d{9}$',
                message='لطفا شماره خود را درست وارد کنید'
            )
        ]
    )

    first_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'نام'
        }),
        label='نام',
        required=True,
    )

    last_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'نام خانوادگی'
        }),
        label='نام خانوادگی',
        required=True,
    )

    avatar = forms.FileField(
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': 'image/*'
        }),
        label='تصویر پروفایل',
        required=False,
        validators=[validate_image_file]
    )

    address = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'آدرس'

        }),
        label='آدرس',
        required=False,
    )

    about_me = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'درباره من',
            'rows': 4

        }),
        label='درباره من',
        required=False,
    )

class ChangePasswordForm(forms.Form):
    password = forms.CharField(
        max_length=100,
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'کلمه عبور جدید'
            }),
        label='کلمه عبور'
    )
    confirm_password = forms.CharField(
        max_length=100,
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'تکرار کلمه عبور جدید'
            }),
        label='تکرار کلمه عبور'
    )

    def clean_confirm_password(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')

        if password == confirm_password:
            return confirm_password

        raise ValidationError('پسورد با تکرارش برابر نیست')

class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=100,
        label='نام کاربری',
        widget=forms.TextInput(
            attrs={
                'placeholder': 'نام کاربری خود را وارد کنید',
                'class': 'form-control'
            }

        )
    )
    password = forms.CharField(
        max_length=100,
        label='کلمه عبور',
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'کلمه عبور را وارد کنید',
                'class': 'form-control',
                'id': 'password'
            }

        )
    )

class AddNewEmployeeModelForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ('username', 'first_name', 'last_name', 'password', 'department')

    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control ltr-input',
            'placeholder': 'نام کاربری',
        }),
        label='نام کاربری',
        required=True,
        validators=[
            RegexValidator(
                r'^[a-zA-Z][a-zA-Z0-9_]{4,}$',
                message='فقط حروف انگلیسی و اعداد مجاز هستند و باید بیشتر از 5 کاراکتر باشد'
            )
        ]
    )

    first_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'نام'
        }),
        label='نام',
        required=True,
    )

    last_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'نام خانوادگی'
        }),
        label='نام خانوادگی',
        required=True,
    )

    password = forms.CharField(
        max_length=100,
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'کلمه عبور'
            }),
        label='کلمه عبور'
    )
    confirm_password = forms.CharField(
        max_length=100,
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'تکرار کلمه عبور'
            }),
        label='تکرار کلمه عبور'
    )

    department = forms.ModelChoiceField(
        queryset=Department.objects.all(),
        widget=forms.Select(attrs={'class': 'form-select'}),
        label='بخش مورد نظر',
        to_field_name='url_title'
    )

    def clean_confirm_password(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')

        if password == confirm_password:
            return confirm_password

        raise ValidationError('پسورد با تکرارش برابر نیست')

    def save(self, commit=True):
        employee = super().save(commit=False)
        employee.set_password(self.cleaned_data['password'])
        if commit:
            employee.save()
        return employee

class EditEmployeeModelForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ('is_administrator', 'is_staff', 'department')

    department = forms.ModelChoiceField(
        queryset=Department.objects.all(),
        widget=forms.Select(attrs={
            'class': 'form-select'
        }),
        label='بخش مورد نظر',
        empty_label="---------",  # برای نمایش گزینه خالی اول
        required=True
    )

    is_administrator = forms.BooleanField(
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        label='مدیر کل',
        required=False
    )

    is_staff = forms.BooleanField(
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        label='مدیر',
        required=False
    )

class EditLetterModelForm(forms.ModelForm):
    class Meta:
        model = Letter
        fields = ('title', 'priority', 'receiver', 'content', 'attachment')

    PRIORITY_CHOICES = (
        (1, 'کم'),
        (2, 'متوسط'),
        (3, 'زیاد')
    )

    title = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'عنوان را وارد کنید'
        }),
        label='عنوان'
    )

    priority = forms.ChoiceField(
        choices=PRIORITY_CHOICES,
        widget=forms.Select(attrs={
            'class': 'form-select'
        }),
        label='میزان اهمیت'
    )

    receiver = forms.ModelChoiceField(
        queryset=Department.objects.all(),
        widget=forms.Select(attrs={
            'class': 'form-select'
        }),
        label='بخش مورد نظر',
        empty_label="---------",  # برای نمایش گزینه خالی اول
        required=True
    )

    content = forms.CharField(
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'توضیحات خود را وارد کنید...',
            'rows': 7
        }),
        label='توضیحات'
    )

    attachment = forms.FileField(
        required=False,
        widget=forms.FileInput(attrs={
            'class': 'form-control',
            'accept': 'image/*,.jpg,.jpeg,.png,.gif,.webp,.bmp'
        }),
        label='آپلود عکس',
        validators=[validate_image_file]
    )

    del_attachment = forms.BooleanField(
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        label='پاک کردن',
        required=False
    )

    def clean(self):
        cleaned_data = super().clean()
        if cleaned_data.get('del_attachment') and not cleaned_data.get('attachment'):
            # اگر کاربر خواست فایل را حذف کند و فایل جدیدی آپلود نکرده باشد
            if self.instance.attachment:
                self.instance.attachment.delete(save=False)
                self.instance.attachment = None
        return cleaned_data

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # نمایش فایل پیوست فعلی اگر وجود دارد
        if self.instance and self.instance.attachment:
            current_file = os.path.basename(self.instance.attachment.name)
            self.fields['attachment'].help_text = f'فایل فعلی: {current_file}'
            self.fields['attachment'].widget.attrs['data-current-file'] = current_file

class AddNewDepartmentModelForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ('title', )

    title = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'عنوان دپارتمان....'}),
        required=True,
        max_length=50,
        label='عنوان دپارتمان'
    )

