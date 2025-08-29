from mongoengine import Document, StringField, DateField, ReferenceField, EmailField
from django.contrib.auth import get_user_model
from datetime import datetime

class Student(Document):
    user_id = StringField(required=True, unique=True)  # Reference to Django User
    student_id = StringField(required=True, unique=True, max_length=20)
    grade_level = StringField(required=True, max_length=10)
    enrollment_date = DateField(default=datetime.now)
    parent_name = StringField(max_length=100)
    parent_phone = StringField(max_length=15)
    emergency_contact = StringField(max_length=100)
    
    meta = {
        'collection': 'students',
        'indexes': [
            'user_id',
            'student_id',
            'grade_level'
        ]
    }
    
    def __str__(self):
        return f"Student - {self.student_id}"
    
    @property
    def user(self):
        """Get the associated Django User"""
        User = get_user_model()
        try:
            return User.objects.get(id=self.user_id)
        except User.DoesNotExist:
            return None

class Teacher(Document):
    user_id = StringField(required=True, unique=True)  # Reference to Django User
    teacher_id = StringField(required=True, unique=True, max_length=20)
    department = StringField(required=True, max_length=100)
    hire_date = DateField(default=datetime.now)
    qualification = StringField(max_length=200)
    specialization = StringField(max_length=200)
    
    meta = {
        'collection': 'teachers',
        'indexes': [
            'user_id',
            'teacher_id',
            'department'
        ]
    }
    
    def __str__(self):
        return f"Teacher - {self.teacher_id}"
    
    @property
    def user(self):
        """Get the associated Django User"""
        User = get_user_model()
        try:
            return User.objects.get(id=self.user_id)
        except User.DoesNotExist:
            return None 