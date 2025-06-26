from django.dispatch import receiver
from django.shortcuts import render, redirect, reverse
from django.views.generic import View
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q
from django.utils import timezone
from django.contrib import messages
from .models import *
from .forms import *

# Create your views here.

@method_decorator(login_required, name='dispatch')
class DashboardView(View):
    def get_context_data(self, request):
        user = request.user
        department = user.department
        today = timezone.now().date()

        letters_filter = Q(receiver=department) | Q(receiver__url_title='all')

        context = {
            'department': department,
            'user': user,

            'count_letters_today': Letter.objects.filter(letters_filter & Q(created_at__date=today)).count(),
            'count_letters_department': Letter.objects.filter(receiver=department).count(),
        }

        if user.is_staff:
            context['total_letters'] =  Letter.objects.all().count()

        return context


    def process_form_data(self, form, user):
        data = form.cleaned_data
        selected_department = Department.objects.get(url_title=data['department'])

        Letter.objects.create(
            title=data['title'],
            content=data['content'],
            priority=data['priority'],
            receiver=selected_department,
            sender=user,
            attachment=data.get('attachment')
        )

    def get(self, request):
        context = self.get_context_data(request)
        context['form'] = SubmitLetterForm()
        return render(request, 'dashboard.html', context)

    def post(self, request):
        form = SubmitLetterForm(request.POST, request.FILES)
        context = self.get_context_data(request)

        if form.is_valid():
            self.process_form_data(form, request.user)
            messages.success(request, 'نامه با موفقیت ثبت شد')
        else:
            messages.error(request, 'خطا در فرم. لطفا اطلاعات را بررسی کنید')

        context['form'] = form
        return render(request, 'dashboard.html', context)

@method_decorator(staff_member_required, name='dispatch')
class EmployeesView(View):
    def get(self, request):
        employees = Employee.objects.all()
        return render(request, 'employees.html', {'employees': employees})


