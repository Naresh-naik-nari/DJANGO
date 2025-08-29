from django.urls import path, include
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.dashboard_view, name='dashboard'),
    path('register/', views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('apply-loan/', views.apply_loan_view, name='apply_loan'),
    path('agent-approval/<int:loan_id>/', views.agent_approval_view, name='agent_approval'),
    path('admin-approval/<int:loan_id>/', views.admin_approval_view, name='admin_approval'),
]