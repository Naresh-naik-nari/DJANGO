from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.utils import timezone
from .models import User, Agent, Customer, Loan
from .forms import LoanApplicationForm, AgentApprovalForm, AdminApprovalForm

def register_view(request):
    if request.method == 'POST':
        # Handle user registration
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        user_type = request.POST['user_type']
        
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
            return render(request, 'registration/register.html')
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            user_type=user_type
        )
        
        if user_type == 'agent':
            Agent.objects.create(
                user=user,
                employee_id=request.POST['employee_id'],
                department=request.POST.get('department', 'Loans')
            )
        elif user_type == 'customer':
            Customer.objects.create(
                user=user,
                date_of_birth=request.POST['date_of_birth'],
                income=request.POST['income'],
                employment_status=request.POST['employment_status']
            )
        
        messages.success(request, 'Registration successful!')
        return redirect('login')
    
    return render(request, 'registration/register.html')

@login_required
def dashboard_view(request):
    user = request.user
    context = {'user': user}
    
    if user.user_type == 'admin':
        context['agents'] = Agent.objects.all()
        context['customers'] = Customer.objects.all()
        context['loans'] = Loan.objects.all().order_by('-application_date')
        return render(request, 'dashboard/admin_dashboard.html', context)
    
    elif user.user_type == 'agent':
        agent = get_object_or_404(Agent, user=user)
        context['agent'] = agent
        context['customers'] = Customer.objects.filter(agent=agent)
        context['loans'] = Loan.objects.filter(customer__agent=agent).order_by('-application_date')
        return render(request, 'dashboard/agent_dashboard.html', context)
    
    elif user.user_type == 'customer':
        customer = get_object_or_404(Customer, user=user)
        context['customer'] = customer
        context['loans'] = Loan.objects.filter(customer=customer).order_by('-application_date')
        return render(request, 'dashboard/customer_dashboard.html', context)
    
    return HttpResponseForbidden()

@login_required
def apply_loan_view(request):
    if request.user.user_type != 'customer':
        return HttpResponseForbidden()
    
    customer = get_object_or_404(Customer, user=request.user)
    
    if request.method == 'POST':
        form = LoanApplicationForm(request.POST)
        if form.is_valid():
            loan = form.save(commit=False)
            loan.customer = customer
            loan.save()
            messages.success(request, 'Loan application submitted successfully!')
            return redirect('dashboard')
    else:
        form = LoanApplicationForm()
    
    return render(request, 'loans/apply_loan.html', {'form': form})

@login_required
def agent_approval_view(request, loan_id):
    if request.user.user_type != 'agent':
        return HttpResponseForbidden()
    
    agent = get_object_or_404(Agent, user=request.user)
    loan = get_object_or_404(Loan, id=loan_id, customer__agent=agent)
    
    if request.method == 'POST':
        form = AgentApprovalForm(request.POST)
        if form.is_valid():
            loan.agent_approval = form.cleaned_data['approval']
            loan.agent_comments = form.cleaned_data['comments']
            loan.agent_approval_date = timezone.now()
            loan.status = 'agent_approved' if loan.agent_approval else 'rejected'
            loan.save()
            messages.success(request, 'Loan status updated successfully!')
            return redirect('dashboard')
    else:
        form = AgentApprovalForm()
    
    return render(request, 'loans/agent_approval.html', {'form': form, 'loan': loan})

@login_required
def admin_approval_view(request, loan_id):
    if request.user.user_type != 'admin':
        return HttpResponseForbidden()
    
    loan = get_object_or_404(Loan, id=loan_id)
    
    if request.method == 'POST':
        form = AdminApprovalForm(request.POST)
        if form.is_valid():
            loan.admin_approval = form.cleaned_data['approval']
            loan.admin_comments = form.cleaned_data['comments']
            loan.admin_approval_date = timezone.now()
            loan.status = 'admin_approved' if loan.admin_approval else 'rejected'
            loan.save()
            messages.success(request, 'Loan status updated successfully!')
            return redirect('dashboard')
    else:
        form = AdminApprovalForm()
    
    return render(request, 'loans/admin_approval.html', {'form': form, 'loan': loan})