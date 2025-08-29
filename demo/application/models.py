
# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

class User(AbstractUser):
    USER_TYPES = (
        ('admin', 'Admin'),
        ('agent', 'Agent'),
        ('customer', 'Customer'),
    )
    user_type = models.CharField(max_length=10, choices=USER_TYPES, default='customer')
    phone = models.CharField(max_length=15, blank=True)
    address = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.username} ({self.get_user_type_display()})"

class Agent(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, limit_choices_to={'user_type': 'agent'})
    employee_id = models.CharField(max_length=20, unique=True)
    department = models.CharField(max_length=100)
    
    def __str__(self):
        return f"Agent: {self.user.username}"

class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, limit_choices_to={'user_type': 'customer'})
    agent = models.ForeignKey(Agent, on_delete=models.SET_NULL, null=True, blank=True)
    date_of_birth = models.DateField()
    income = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal('0.01'))])
    employment_status = models.CharField(max_length=50)
    
    def __str__(self):
        return f"Customer: {self.user.username}"

class Loan(models.Model):
    LOAN_TYPES = (
        ('personal', 'Personal Loan'),
        ('home', 'Home Loan'),
        ('car', 'Car Loan'),
        ('business', 'Business Loan'),
    )
    
    APPROVAL_STATUS = (
        ('pending', 'Pending'),
        ('agent_approved', 'Agent Approved'),
        ('admin_approved', 'Admin Approved'),
        ('rejected', 'Rejected'),
    )
    
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    loan_type = models.CharField(max_length=20, choices=LOAN_TYPES)
    amount = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal('1000'))])
    purpose = models.TextField()
    duration_months = models.PositiveIntegerField()
    status = models.CharField(max_length=20, choices=APPROVAL_STATUS, default='pending')
    agent_approval = models.BooleanField(null=True, blank=True)
    agent_approval_date = models.DateTimeField(null=True, blank=True)
    agent_comments = models.TextField(blank=True)
    admin_approval = models.BooleanField(null=True, blank=True)
    admin_approval_date = models.DateTimeField(null=True, blank=True)
    admin_comments = models.TextField(blank=True)
    application_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.customer.user.username} - {self.get_loan_type_display()} - ${self.amount}"
    