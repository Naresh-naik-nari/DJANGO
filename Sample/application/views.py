from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate

from .models import CustomUser
from .serailizer import (
    CustomUserSerializer, CustomUserUpdateSerializer, LoginSerializer,
    UserProfileSerializer
)
from .permissions import (
    IsAdminUser, IsTeacherUser, IsStudentUser, IsAdminOrTeacher,
    IsAdminOrSelf, IsAdminOrTeacherOrSelf
)


# Authentication and User Management Views


# Authentication Views
@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """
    Login endpoint that returns JWT tokens
    """
    print(f"Login data received: {request.data}")
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.validated_data['user']
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'access_token': str(refresh.access_token),
            'refresh_token': str(refresh),
            'user': {
                'id': user.id,
                'email': user.email,
                'username': user.username,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'role': user.role,
                'is_active': user.is_active
            }
        })
    else:
        print(f"Login validation errors: {serializer.errors}")
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    """
    Register endpoint for new users
    """
    print(f"Registration data received: {request.data}")
    serializer = CustomUserSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'access_token': str(refresh.access_token),
            'refresh_token': str(refresh),
            'user': {
                'id': user.id,
                'email': user.email,
                'username': user.username,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'role': user.role,
                'is_active': user.is_active
            }
        }, status=status.HTTP_201_CREATED)
    else:
        print(f"Validation errors: {serializer.errors}")
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile_view(request):
    """
    Get current user's profile
    """
    serializer = UserProfileSerializer(request.user)
    return Response(serializer.data)

@api_view(['PUT', 'PATCH'])
@permission_classes([IsAuthenticated])
def update_profile_view(request):
    """
    Update current user's profile
    """
    serializer = CustomUserUpdateSerializer(request.user, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# User Management Views (Admin Only)
class UserListView(generics.ListAPIView):
    """
    List all users (Admin only)
    """
    queryset = CustomUser.objects.all()
    serializer_class = CustomUserSerializer
    permission_classes = [IsAdminUser]
    filterset_fields = ['role', 'is_active']
    search_fields = ['email', 'username', 'first_name', 'last_name']
    ordering_fields = ['date_joined', 'email', 'username']

class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Retrieve, update, or delete a user (Admin only)
    """
    queryset = CustomUser.objects.all()
    serializer_class = CustomUserUpdateSerializer
    permission_classes = [IsAdminUser]

# Student and Teacher views are now in mongo_views.py using MongoDB

# Dashboard Views
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_view(request):
    """
    Dashboard with role-specific data
    """
    from .mongo_models import Student, Teacher
    
    user = request.user
    
    if user.is_admin:
        recent_users = CustomUser.objects.order_by('-date_joined')[:5]
        data = {
            'total_users': CustomUser.objects.count(),
            'total_students': Student.objects.count(),
            'total_teachers': Teacher.objects.count(),
            'recent_users': CustomUserSerializer(recent_users, many=True).data,
            'role': 'admin'
        }
    elif user.is_teacher:
        recent_students = Student.objects.order_by('-enrollment_date')[:5]
        from .mongo_serializers import StudentSerializer
        data = {
            'total_students': Student.objects.count(),
            'recent_students': StudentSerializer(recent_students, many=True).data,
            'role': 'teacher'
        }
    else:
        # Student dashboard
        try:
            student_profile = Student.objects.get(user_id=str(user.id))
            from .mongo_serializers import StudentSerializer
            data = {
                'student_profile': StudentSerializer(student_profile).data,
                'role': 'student'
            }
        except Student.DoesNotExist:
            data = {
                'message': 'Student profile not found',
                'role': 'student'
            }
    
    return Response(data)