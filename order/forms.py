from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['customer', 'description', 'amount', 'paid', 'date_received', 'completed', 'date_collected']
        widgets = {
            'date_received': forms.DateInput(attrs={'type': 'date'}),
            'date_collected': forms.DateInput(attrs={'type': 'date'}),
        }
