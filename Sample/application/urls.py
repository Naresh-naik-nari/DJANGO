from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from . import views
from . import mongo_views

router = DefaultRouter()
# MongoDB viewsets are registered separately below

urlpatterns = [
    # Authentication endpoints
    path('auth/login/', views.login_view, name='login'),
    path('auth/register/', views.register_view, name='register'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # User profile endpoints
    path('profile/', views.user_profile_view, name='user_profile'),
    path('profile/update/', views.update_profile_view, name='update_profile'),
    
    # User management (Admin only)
    path('users/', views.UserListView.as_view(), name='user_list'),
    path('users/<int:pk>/', views.UserDetailView.as_view(), name='user_detail'),
    
    # Student endpoints (MongoDB)
    path('students/list/', mongo_views.StudentListView.as_view(), name='student_list'),
    path('students/<str:pk>/', mongo_views.StudentDetailView.as_view(), name='student_detail'),
    
    # Teacher endpoints (MongoDB)
    path('teachers/list/', mongo_views.TeacherListView.as_view(), name='teacher_list'),
    path('teachers/<str:pk>/', mongo_views.TeacherDetailView.as_view(), name='teacher_detail'),
    
    # Dashboard
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # MongoDB endpoints (not using router)
    path('students/', mongo_views.StudentViewSet.as_view({'get': 'list', 'post': 'create'}), name='student-list'),
    path('students/<str:pk>/', mongo_views.StudentViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}), name='student-detail'),
    path('teachers/', mongo_views.TeacherViewSet.as_view({'get': 'list', 'post': 'create'}), name='teacher-list'),
    path('teachers/<str:pk>/', mongo_views.TeacherViewSet.as_view({'get': 'retrieve', 'put': 'update', 'patch': 'partial_update', 'delete': 'destroy'}), name='teacher-detail'),
    
    # Include router URLs
    path('', include(router.urls)),
] 