from rest_framework import permissions

class IsAdminUser(permissions.BasePermission):
    """
    Custom permission to only allow admin users.
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_admin

class IsTeacherUser(permissions.BasePermission):
    """
    Custom permission to only allow teacher users.
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_teacher

class IsStudentUser(permissions.BasePermission):
    """
    Custom permission to only allow student users.
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_student

class IsAdminOrTeacher(permissions.BasePermission):
    """
    Custom permission to allow admin or teacher users.
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated and (request.user.is_admin or request.user.is_teacher)

class IsAdminOrSelf(permissions.BasePermission):
    """
    Custom permission to allow admin users or the user themselves.
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        # Admin can access any object
        if request.user.is_admin:
            return True
        
        # Users can access their own profile
        if hasattr(obj, 'user'):
            return obj.user == request.user
        elif hasattr(obj, 'id'):
            return obj.id == request.user.id
        
        return False

class IsAdminOrTeacherOrSelf(permissions.BasePermission):
    """
    Custom permission to allow admin, teacher users, or the user themselves.
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated
    
    def has_object_permission(self, request, view, obj):
        # Admin can access any object
        if request.user.is_admin:
            return True
        
        # Teachers can access student objects
        if request.user.is_teacher and hasattr(obj, 'user') and obj.user.is_student:
            return True
        
        # Users can access their own profile
        if hasattr(obj, 'user'):
            return obj.user == request.user
        elif hasattr(obj, 'id'):
            return obj.id == request.user.id
        
        return False 