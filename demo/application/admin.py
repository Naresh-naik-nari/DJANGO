from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Agent, Customer, Loan

class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'user_type', 'is_staff', 'is_active')
    list_filter = ('user_type', 'is_staff', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('user_type', 'phone', 'address')}),
    )

@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ('user', 'employee_id', 'department')
    search_fields = ('user__username', 'employee_id')

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('user', 'agent', 'employment_status', 'income')
    list_filter = ('employment_status', 'agent')
    search_fields = ('user__username',)

@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ('customer', 'loan_type', 'amount', 'status', 'application_date')
    list_filter = ('loan_type', 'status', 'application_date')
    search_fields = ('customer__user__username',)
    readonly_fields = ('application_date', 'updated_date')

admin.site.register(User, CustomUserAdmin)