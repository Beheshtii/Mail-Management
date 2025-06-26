from django import forms
from .models import Letter, Department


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


