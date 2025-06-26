from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('employees/', views.EmployeesView.as_view(), name='employees'),
]