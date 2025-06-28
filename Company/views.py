from urllib.request import Request
from django.contrib.auth import login, logout
from django.dispatch import receiver
from django.shortcuts import render, redirect, reverse
from django.views.generic import View, ListView
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.template.loader import render_to_string
from django.db.models import Q
from django.utils import timezone
from django.http import JsonResponse
from django.core.exceptions import PermissionDenied
from django.contrib import messages
from .models import *
from .forms import *

# Create your views here.



def administrator_required(view_func):
    def check_user(request, *args, **kwargs):
        if request.user.is_authenticated and (request.user.is_administrator):
            return view_func(request, *args, **kwargs)
        raise PermissionDenied
    return check_user

class LoginView(View):
    def get(self, request):
        form = LoginForm()
        return render(request, 'login.html', {'form': form})

    def post(self, request):
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            user_password = form.cleaned_data.get('password')
            user = Employee.objects.filter(username__iexact=username).first()

            if ( user is not None ) and ( user.check_password(user_password) ):
                if user.is_active:
                    login(request, user)
                    return redirect(reverse('dashboard'))
                else:
                    messages.error(request, 'این حساب توسط مدیریت مسدود شده')
            else:
                messages.error(request, 'مشخصات وارد شده یافت نشد')

        return render(request, 'login.html', {'form': form})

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

        if user.is_administrator:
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

        form = SubmitLetterForm()
        context['form'] = form
        return render(request, 'dashboard.html', context)

@method_decorator(login_required, name='dispatch')
class ProfileView(View):
    def get(self, request):
        current_user = Employee.objects.filter(id=request.user.id).first()
        edit_form = ProfileModelForm(instance=current_user)
        context = {
            'form': edit_form,
            'current_user': current_user,
        }
        return render(request, 'profile.html', context)

    def post(self, request):
        current_user = Employee.objects.filter(id=request.user.id).first()
        edit_form = ProfileModelForm(request.POST, request.FILES, instance=current_user)
        if edit_form.is_valid():
            edit_form.save(commit=True)
            messages.success(request, 'پروفایل با موفقیت ذخیره شد')

        context = {
            'form': edit_form,
            'user': current_user,
        }
        return render(request, 'profile.html', context)

@method_decorator(administrator_required, name='dispatch')
class EmployeeView(View):
    def get(self, request):
        employees = Employee.objects.all()
        return render(request, 'employee.html', {'employees': employees})

@method_decorator(administrator_required, name='dispatch')
class ChangeStatusView(View):
    def get(self, request):
        user_id = request.GET.get('user_id')
        if not user_id:
            return redirect(reverse('employee'))
        user = Employee.objects.get(id=int(user_id))
        if user.is_active:
            user.is_active = False
            user.save()
        else:
            user.is_active = True
            user.save()

        employees = Employee.objects.all()
        context = {'employees': employees, 'user': user}

        content = render_to_string('includes/employee_change_status.html', context)
        return JsonResponse({
            'content': content
        })

class EmployeeLettersView(View):
    def get(self, request):
        if request.user.is_administrator:
            letters = Letter.objects.all()
        else:
            letters = Letter.objects.filter(receiver=request.user.department).all()

        departments = Department.objects.all()

        context = {
            'letters': letters,
            'departments': departments,
        }

        department = request.GET.get('department')
        if department and request.user.is_administrator:
            letters = Letter.objects.filter(receiver__url_title=department)
            departments = Department.objects.all()
            context = {
                'letters': letters,
                'departments': departments,
            }

            content = render_to_string('includes/letters_include.html', context)
            return JsonResponse({
                'content': content
            })


        return render(request, 'letters.html', context)

@method_decorator(administrator_required, name='dispatch')
class AddEmployeeView(View):
    def get(self, request):
        form = AddNewEmployeeModelForm()
        return render(request, 'add_new_employee.html', {'form': form})

    def post(self, request):
        form = AddNewEmployeeModelForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'کارمند با موفقیت اضافه شد')

        return render(request, 'add_new_employee.html', {'form': form})

class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect(reverse('login'))