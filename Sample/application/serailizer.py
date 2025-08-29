from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import CustomUser, Post, postDetailes

class CustomUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True)
    
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'username', 'first_name', 'last_name', 'role', 
                 'phone_number', 'address', 'date_of_birth', 'profile_picture', 
                 'password', 'confirm_password', 'is_active', 'date_joined']
        read_only_fields = ['id', 'date_joined']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['confirm_password']:
            raise serializers.ValidationError("Passwords don't match")
        
        # Check if email already exists
        email = attrs.get('email')
        if email and CustomUser.objects.filter(email=email).exists():
            raise serializers.ValidationError("A user with this email already exists.")
        
        # Check if username already exists
        username = attrs.get('username')
        if username and CustomUser.objects.filter(username=username).exists():
            raise serializers.ValidationError("A user with this username already exists.")
        
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')
        user = CustomUser.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user

# Legacy model serializers (kept for backward compatibility)
class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'

class PostDetailesSerializer(serializers.ModelSerializer):
    class Meta:
        model = postDetailes
        fields = '__all__'

class CustomUserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'username', 'first_name', 'last_name', 'role', 
                 'phone_number', 'address', 'date_of_birth', 'profile_picture', 
                 'is_active']
        read_only_fields = ['id', 'email']

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField()
    
    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        
        if email and password:
            user = authenticate(email=email, password=password)
            if not user:
                raise serializers.ValidationError('Invalid credentials')
            if not user.is_active:
                raise serializers.ValidationError('User account is disabled')
            attrs['user'] = user
        else:
            raise serializers.ValidationError('Must include email and password')
        
        return attrs

# Student and Teacher serializers are now in mongo_serializers.py using MongoDB

class UserProfileSerializer(serializers.ModelSerializer):
    # Student and Teacher profiles are now in MongoDB
    # They will be fetched separately if needed
    
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'username', 'first_name', 'last_name', 'role', 
                 'phone_number', 'address', 'date_of_birth', 'profile_picture', 
                 'is_active', 'date_joined']
        read_only_fields = ['id', 'date_joined']