from django import forms
from .models import Customer, Measurement

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = '__all__'  # Includes all fields

class MeasurementForm(forms.ModelForm):
    class Meta:
        model = Measurement
        exclude = ['customer']  # Customer is set automatically
