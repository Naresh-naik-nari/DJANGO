from rest_framework import generics, viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from .mongo_models import Student, Teacher
from .mongo_serializers import (
    StudentSerializer, StudentCreateSerializer,
    TeacherSerializer, TeacherCreateSerializer
)
from .permissions import (
    IsAdminUser, IsTeacherUser, IsStudentUser, IsAdminOrTeacher,
    IsAdminOrSelf, IsAdminOrTeacherOrSelf
)

User = get_user_model()

class StudentViewSet(viewsets.ModelViewSet):
    """
    CRUD operations for students using MongoDB
    """
    queryset = Student.objects.all()
    permission_classes = [IsAdminOrTeacherOrSelf]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return StudentCreateSerializer
        return StudentSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            return [IsAdminUser()]
        return super().get_permissions()
    
    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Student.objects.all()
        elif user.is_teacher:
            return Student.objects.all()
        else:
            return Student.objects.filter(user_id=str(user.id))
    
    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            student = serializer.save()
            return Response(StudentSerializer(student).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def retrieve(self, request, pk=None):
        try:
            student = Student.objects.get(id=pk)
            serializer = StudentSerializer(student)
            return Response(serializer.data)
        except Student.DoesNotExist:
            return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)
    
    def update(self, request, pk=None):
        try:
            student = Student.objects.get(id=pk)
            serializer = StudentSerializer(student, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Student.DoesNotExist:
            return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)
    
    def destroy(self, request, pk=None):
        try:
            student = Student.objects.get(id=pk)
            student.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Student.DoesNotExist:
            return Response({'error': 'Student not found'}, status=status.HTTP_404_NOT_FOUND)

class StudentListView(generics.ListAPIView):
    """
    List students with filtering and search using MongoDB
    """
    serializer_class = StudentSerializer
    permission_classes = [IsAdminOrTeacher]
    
    def get_queryset(self):
        queryset = Student.objects.all()
        
        # Filter by grade level
        grade_level = self.request.query_params.get('grade_level', None)
        if grade_level:
            queryset = queryset.filter(grade_level=grade_level)
        
        # Search by student ID
        student_id = self.request.query_params.get('student_id', None)
        if student_id:
            queryset = queryset.filter(student_id__icontains=student_id)
        
        # Search by parent name
        parent_name = self.request.query_params.get('parent_name', None)
        if parent_name:
            queryset = queryset.filter(parent_name__icontains=parent_name)
        
        return queryset

class StudentDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Retrieve, update, or delete a student using MongoDB
    """
    serializer_class = StudentSerializer
    permission_classes = [IsAdminOrTeacherOrSelf]
    
    def get_object(self):
        pk = self.kwargs.get('pk')
        try:
            return Student.objects.get(id=pk)
        except Student.DoesNotExist:
            return None
    
    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return [IsAdminUser()]
        return super().get_permissions()

class TeacherViewSet(viewsets.ModelViewSet):
    """
    CRUD operations for teachers using MongoDB
    """
    queryset = Teacher.objects.all()
    permission_classes = [IsAdminOrSelf]
    
    def get_serializer_class(self):
        if self.action == 'create':
            return TeacherCreateSerializer
        return TeacherSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'destroy']:
            return [IsAdminUser()]
        return super().get_permissions()
    
    def get_queryset(self):
        user = self.request.user
        if user.is_admin:
            return Teacher.objects.all()
        else:
            return Teacher.objects.filter(user_id=str(user.id))
    
    def list(self, request):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
    
    def create(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            teacher = serializer.save()
            return Response(TeacherSerializer(teacher).data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def retrieve(self, request, pk=None):
        try:
            teacher = Teacher.objects.get(id=pk)
            serializer = TeacherSerializer(teacher)
            return Response(serializer.data)
        except Teacher.DoesNotExist:
            return Response({'error': 'Teacher not found'}, status=status.HTTP_404_NOT_FOUND)
    
    def update(self, request, pk=None):
        try:
            teacher = Teacher.objects.get(id=pk)
            serializer = TeacherSerializer(teacher, data=request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data)
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        except Teacher.DoesNotExist:
            return Response({'error': 'Teacher not found'}, status=status.HTTP_404_NOT_FOUND)
    
    def destroy(self, request, pk=None):
        try:
            teacher = Teacher.objects.get(id=pk)
            teacher.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Teacher.DoesNotExist:
            return Response({'error': 'Teacher not found'}, status=status.HTTP_404_NOT_FOUND)

class TeacherListView(generics.ListAPIView):
    """
    List teachers with filtering and search using MongoDB
    """
    serializer_class = TeacherSerializer
    permission_classes = [IsAdminUser]
    
    def get_queryset(self):
        queryset = Teacher.objects.all()
        
        # Filter by department
        department = self.request.query_params.get('department', None)
        if department:
            queryset = queryset.filter(department=department)
        
        # Search by teacher ID
        teacher_id = self.request.query_params.get('teacher_id', None)
        if teacher_id:
            queryset = queryset.filter(teacher_id__icontains=teacher_id)
        
        # Search by specialization
        specialization = self.request.query_params.get('specialization', None)
        if specialization:
            queryset = queryset.filter(specialization__icontains=specialization)
        
        return queryset

class TeacherDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Retrieve, update, or delete a teacher using MongoDB
    """
    serializer_class = TeacherSerializer
    permission_classes = [IsAdminOrSelf]
    
    def get_object(self):
        pk = self.kwargs.get('pk')
        try:
            return Teacher.objects.get(id=pk)
        except Teacher.DoesNotExist:
            return None
    
    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return [IsAdminUser()]
        return super().get_permissions() 