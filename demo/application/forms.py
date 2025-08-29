from django import forms
from .models import Loan

class LoanApplicationForm(forms.ModelForm):
    class Meta:
        model = Loan
        fields = ['loan_type', 'amount', 'purpose', 'duration_months']
        widgets = {
            'purpose': forms.Textarea(attrs={'rows': 4}),
            'amount': forms.NumberInput(attrs={'step': '0.01'}),
        }

class AgentApprovalForm(forms.Form):
    approval = forms.BooleanField(required=False, label='Approve this loan?')
    comments = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False)

class AdminApprovalForm(forms.Form):
    approval = forms.BooleanField(required=False, label='Approve this loan?')
    comments = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False)