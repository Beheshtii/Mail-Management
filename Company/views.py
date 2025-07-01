from urllib.request import Request
from django.contrib.auth import login, logout
from django.core.paginator import Paginator, PageNotAnInteger, EmptyPage
from django.dispatch import receiver
from django.shortcuts import render, redirect, reverse, get_object_or_404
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
        if request.user.is_authenticated:
            return redirect(reverse('dashboard'))

        form = LoginForm()
        return render(request, 'login.html', {'form': form})

    def post(self, request):
        if request.user.is_authenticated:
            return redirect(reverse('dashboard'))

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
class HomeView(View):
    def get(self, request):
        return redirect('dashboard')

@method_decorator(login_required, name='dispatch')
class DashboardView(View):
    def get_context_data(self, request):
        user = request.user
        department = user.department
        today = timezone.now().date()

        context = {
            'department': department,
            'user': user,
            'count_letters_today': Letter.objects.filter(Q(receiver=department) & Q(created_at__date=today)).count(),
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

        if form.is_valid():
            self.process_form_data(form, request.user)
            messages.success(request, 'نامه با موفقیت ثبت شد')
        else:
            messages.error(request, 'خطا در فرم. لطفا اطلاعات را بررسی کنید')

        context = self.get_context_data(request)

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

@method_decorator(login_required, name='dispatch')
class ChangePasswordView(View):
    def get(self, request):
        form = ChangePasswordForm()
        return render(request, 'change_password.html', {'form': form})

    def post(self, request):
        form = ChangePasswordForm(request.POST)
        user = request.user
        if form.is_valid():
            password = form.cleaned_data.get('password')
            user.set_password(password)
            user.save()
            messages.success(request, 'کلمه عبور با موفقیت تغییر کرد')

        return render(request, 'change_password.html', {'form': form})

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

@method_decorator(login_required, name='dispatch')
class EmployeeLettersView(View):
    def get(self, request):
        ITEMS_PER_PAGE = 10

        page_number = request.GET.get('page', 1)

        if request.user.is_administrator:
            letters = Letter.objects.all().order_by('-created_at')
        else:
            letters = Letter.objects.filter(Q(receiver=request.user.department) | Q(sender=request.user)).order_by('-created_at')

        departments = Department.objects.all()

        paginator = Paginator(letters, ITEMS_PER_PAGE)

        try:
            page_obj = paginator.page(page_number)
        except PageNotAnInteger:
            page_obj = paginator.page(1)
        except EmptyPage:
            page_obj = paginator.page(paginator.num_pages)

        context = {
            'letters': page_obj,
            'departments': departments,
            'for_user': True,
            'page_obj': page_obj,
            'request': request
        }

        department = request.GET.get('department')
        username = request.GET.get('username')

        if department:
            if department == "my-incoming-letters":
                letters = Letter.objects.filter(sender=request.user).order_by('-created_at')
            elif department == "my-sent-letters":
                letters = Letter.objects.filter(receiver__url_title=request.user.department.url_title).order_by('-created_at')
            elif department == "all-letters":
                letters = Letter.objects.filter(Q(receiver=request.user.department) | Q(sender=request.user)).order_by('-created_at')
            elif department == "my-sent-letters-today":
                today = timezone.now().date()
                letters = Letter.objects.filter(receiver__url_title=request.user.department.url_title, created_at__date=today).order_by('-created_at')
            elif request.user.is_administrator:
                letters = Letter.objects.filter(receiver__url_title=department).order_by('-created_at')

            paginator = Paginator(letters, ITEMS_PER_PAGE)
            page_obj = paginator.page(page_number)

            context = {
                'letters': page_obj,
                'departments': departments,
                'for_user': True,
                'page_obj': page_obj,
                'request': request
            }

            content = render_to_string('includes/letters_include.html', context)
            return JsonResponse({
                'content': content
            })

        elif username and request.user.is_administrator:
            User = Employee.objects.filter(username=username).first()
            letters = Letter.objects.filter(sender=User).order_by('-created_at')
            paginator = Paginator(letters, ITEMS_PER_PAGE)
            page_obj = paginator.page(page_number)

            context = {
                'letters': page_obj,
                'departments': departments,
                'for_user': False,
                'page_obj': page_obj,
                'request': request
            }

        return render(request, 'letters.html', context)

@method_decorator(login_required, name='dispatch')
class EditLetterView(View):
    def get(self, request, letter_id):
        letter = Letter.objects.filter(letter_id=letter_id, sender=request.user).first()
        form = EditLetterModelForm(instance=letter)

        return render(request, 'edit_letter.html', {'letter': letter, 'form': form})

    def post(self, request, letter_id):
        letter = Letter.objects.filter(letter_id=letter_id, sender=request.user).first()
        form = EditLetterModelForm(request.POST, request.FILES, instance=letter)

        if form.is_valid():
            if form.cleaned_data.get('del_attachment'):
                if letter.attachment:
                    letter.attachment.delete(save=False)
                    letter.attachment = None
                    letter.save()

            form.save()
            messages.success(request, 'تغییرات نامه با موفقیت ثبت شد')

        return render(request, 'edit_letter.html', {'letter': letter, 'form': form})

@method_decorator(login_required, name='dispatch')
class DeleteLetterView(View):
    def get(self, request):
        letter_id = request.GET.get('letter_id')
        letter = Letter.objects.filter(letter_id=letter_id, sender=request.user).first()
        if letter:
            letter.delete()
            json_res = {
                'text': 'نامه مدنظر با موفقیت حذف شد',
                'icon': 'success',
            }
        else:
            json_res = {
                'text': 'نامه مدنظر یافت نشد',
                'icon': 'error'
            }

        if request.user.is_administrator:
            letters = Letter.objects.all().order_by('-created_at')
        else:
            letters = Letter.objects.filter(Q(receiver=request.user.department) | Q(sender=request.user)).order_by('-created_at')

        content = render_to_string('includes/letters_include.html', {'letters': letters, 'request': request})
        json_res['content'] = content
        return JsonResponse(json_res)

@method_decorator(administrator_required, name='dispatch')
class AddEmployeeView(View):
    def get(self, request):
        form = AddNewEmployeeModelForm()
        departments = Department.objects.all()
        return render(request, 'add_new_employee.html', {'form': form, 'departments': departments})

    def post(self, request):
        form = AddNewEmployeeModelForm(request.POST)
        departments = Department.objects.all()
        if form.is_valid():
            form.save()
            messages.success(request, 'کارمند با موفقیت اضافه شد')

        return render(request, 'add_new_employee.html', {'form': form, 'departments': departments})

@method_decorator(administrator_required, name='dispatch')
class EditEmployeeView(View):
    def get(self, request, username):
        user = get_object_or_404(Employee, username=username)
        departments = Department.objects.all()
        form = EditEmployeeModelForm(instance=user)
        return render(request, 'edit_employee_department.html', {'form': form, 'user': user, 'departments': departments})

    def post(self, request, username):
        user = get_object_or_404(Employee, username=username)
        departments = Department.objects.all()
        form = EditEmployeeModelForm(request.POST, instance=user)

        if form.is_valid():
            form.save()
            messages.success(request, 'اطلاعات با موفقیت ذخیره شد')

        return render(request, 'edit_employee_department.html', {'form': form, 'user': user, 'departments': departments})

@method_decorator(login_required, name='dispatch')
class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect(reverse('login'))

@method_decorator(administrator_required, name='dispatch')
class DepartmentView(View):
    def get(self, request):
        form = AddNewDepartmentModelForm()
        departments = Department.objects.all()
        return render(request, 'departments.html', {'departments': departments, 'form': form})


    def post(self, request):
        form = AddNewDepartmentModelForm(request.POST)

        if form.is_valid():
           form.save()
           messages.success(request,'دپارتمان با موفقت اضافه شد')

        form = AddNewDepartmentModelForm()
        departments = Department.objects.all()
        return render(request, 'departments.html', {'departments': departments, 'form': form})

@method_decorator(administrator_required, name='dispatch')
class DeleteDepartmentView(View):
    def get(self, request):
        department_id = request.GET.get('department_id')
        print(department_id)
        department = Department.objects.filter(id=department_id).first()
        if department:
            print(department.id)
            department.delete()
            json_res = {
                'text': 'دپارتمان مدنظر با موفقیت حذف شد',
                'icon': 'success',
            }
        else:
            json_res = {
                'text': 'دپارتمان مدنظر یافت نشد',
                'icon': 'error'
            }

        departments = Department.objects.all()
        content = render_to_string('includes/departments_include.html', {'departments': departments})
        json_res['content'] = content
        return JsonResponse(json_res)