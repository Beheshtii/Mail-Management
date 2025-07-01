from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),

    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('profile/change-password/', views.ChangePasswordView.as_view(), name='change-password'),

    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),

    # Employee
    path('employee/', views.EmployeeView.as_view(), name='employee'),
    path('employee/change-status/', views.ChangeStatusView.as_view(), name='change-status'),
    path('employee/letters/', views.EmployeeLettersView.as_view(), name='employee-letters'),
    path('employee/add/', views.AddEmployeeView.as_view(), name='add-employee'),
    path('employee/edit/<str:username>', views.EditEmployeeView.as_view(), name='edit-employee'),

    path('letter/edit/<str:letter_id>', views.EditLetterView.as_view(), name='edit-letter'),
    path('letter/delete/', views.DeleteLetterView.as_view(), name='delete-letter'),

    path('department/', views.DepartmentView.as_view(), name='department'),
    path('department/delete/', views.DeleteDepartmentView.as_view(), name='delete-department'),

]
