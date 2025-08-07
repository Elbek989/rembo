

from django import forms
from .models import Client,Driver,Deal

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['username', 'password', 'phone']
        widgets = {
            'password': forms.PasswordInput(),
        }
class DriverForm(forms.ModelForm):
    class Meta:
        model = Driver
        fields = ['username', 'password', 'phone', 'address', 'taxy_cat', 'car', 'car_number', 'price']
        widgets = {
            'password': forms.PasswordInput(),
        }
class DealForm(forms.ModelForm):
    class Meta:
        model = Deal
        fields = ['distance', 'category']