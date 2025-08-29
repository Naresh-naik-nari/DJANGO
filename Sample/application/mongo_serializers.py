from rest_framework import serializers
from django.contrib.auth import get_user_model
from .mongo_models import Student, Teacher
from .serailizer import CustomUserSerializer

User = get_user_model()

class StudentSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    user_id = serializers.CharField(required=True)
    student_id = serializers.CharField(max_length=20, required=True)
    grade_level = serializers.CharField(max_length=10, required=True)
    enrollment_date = serializers.DateField(read_only=True)
    parent_name = serializers.CharField(max_length=100, required=False, allow_blank=True)
    parent_phone = serializers.CharField(max_length=15, required=False, allow_blank=True)
    emergency_contact = serializers.CharField(max_length=100, required=False, allow_blank=True)
    
    # Nested user data
    user = CustomUserSerializer(read_only=True)
    
    def validate_student_id(self, value):
        if Student.objects.filter(student_id=value).first():
            raise serializers.ValidationError("Student ID already exists")
        return value
    
    def validate_user_id(self, value):
        try:
            user = User.objects.get(id=value)
            if user.role != 'student':
                raise serializers.ValidationError("User must have student role")
        except User.DoesNotExist:
            raise serializers.ValidationError("User does not exist")
        return value
    
    def create(self, validated_data):
        return Student.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance

class StudentCreateSerializer(serializers.Serializer):
    user = CustomUserSerializer()
    student_id = serializers.CharField(max_length=20, required=True)
    grade_level = serializers.CharField(max_length=10, required=True)
    parent_name = serializers.CharField(max_length=100, required=False, allow_blank=True)
    parent_phone = serializers.CharField(max_length=15, required=False, allow_blank=True)
    emergency_contact = serializers.CharField(max_length=100, required=False, allow_blank=True)
    
    def validate_student_id(self, value):
        if Student.objects.filter(student_id=value).first():
            raise serializers.ValidationError("Student ID already exists")
        return value
    
    def create(self, validated_data):
        user_data = validated_data.pop('user')
        user_data['role'] = 'student'
        user = User.objects.create_user(**user_data)
        
        student_data = {
            'user_id': str(user.id),
            **validated_data
        }
        return Student.objects.create(**student_data)

class TeacherSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    user_id = serializers.CharField(required=True)
    teacher_id = serializers.CharField(max_length=20, required=True)
    department = serializers.CharField(max_length=100, required=True)
    hire_date = serializers.DateField(read_only=True)
    qualification = serializers.CharField(max_length=200, required=False, allow_blank=True)
    specialization = serializers.CharField(max_length=200, required=False, allow_blank=True)
    
    # Nested user data
    user = CustomUserSerializer(read_only=True)
    
    def validate_teacher_id(self, value):
        if Teacher.objects.filter(teacher_id=value).first():
            raise serializers.ValidationError("Teacher ID already exists")
        return value
    
    def validate_user_id(self, value):
        try:
            user = User.objects.get(id=value)
            if user.role != 'teacher':
                raise serializers.ValidationError("User must have teacher role")
        except User.DoesNotExist:
            raise serializers.ValidationError("User does not exist")
        return value
    
    def create(self, validated_data):
        return Teacher.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance

class TeacherCreateSerializer(serializers.Serializer):
    user = CustomUserSerializer()
    teacher_id = serializers.CharField(max_length=20, required=True)
    department = serializers.CharField(max_length=100, required=True)
    qualification = serializers.CharField(max_length=200, required=False, allow_blank=True)
    specialization = serializers.CharField(max_length=200, required=False, allow_blank=True)
    
    def validate_teacher_id(self, value):
        if Teacher.objects.filter(teacher_id=value).first():
            raise serializers.ValidationError("Teacher ID already exists")
        return value
    
    def create(self, validated_data):
        user_data = validated_data.pop('user')
        user_data['role'] = 'teacher'
        user = User.objects.create_user(**user_data)
        
        teacher_data = {
            'user_id': str(user.id),
            **validated_data
        }
        return Teacher.objects.create(**teacher_data) 