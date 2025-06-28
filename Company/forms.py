from django import forms
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from .models import *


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
        label='آپلود عکس'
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
        to_field_name='url_title'  # اگر می‌خواهید با url_title نمایش داده شود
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




