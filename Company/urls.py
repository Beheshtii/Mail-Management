from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('profile/', views.ProfileView.as_view(), name='profile'),


    path('login/', views.LoginView.as_view(), name='login'),
    path('logout/', views.LogoutView.as_view(), name='logout'),

    # Employee
    path('employee/', views.EmployeeView.as_view(), name='employee'),
    path('employee/change-status/', views.ChangeStatusView.as_view(), name='change-status'),
    path('employee/letters/', views.EmployeeLettersView.as_view(), name='employee-letters'),
    path('employee/add/', views.AddEmployeeView.as_view(), name='add-employee'),

]
