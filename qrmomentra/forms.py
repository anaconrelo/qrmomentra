from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from qrmomentra_user.models import User


class LoginForm(forms.ModelForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control border border-grey rounded',
        'placeholder': 'E-Mail',
        'required': True,
    }))
    
    class Meta:
        model = User
        fields = ['username', 'password']
        widgets = {
            'password': forms.PasswordInput(attrs={
                'class': 'form-control border border-grey rounded',
                'placeholder': 'Password',
                'required': True,
            }),
        }

class RegisterForm(UserCreationForm):
    password1 = forms.CharField(
        label="Confirm password",
        widget=forms.PasswordInput(attrs={'class':'form-control border border-grey', 'type':'password', 'placeholder':'Password', 'required':True}),
    )
    password2 = forms.CharField(
        label="Confirm password",
        widget=forms.PasswordInput(attrs={'class':'form-control border border-grey', 'type':'password', 'required':True, 'placeholder':'Confirm Password'}),
    )
    class Meta:
        model = User
        fields = ['name',  'email']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'style': 'text-transform: uppercase;', 'required':True, 'placeholder': 'Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'required':True, 'placeholder': 'E-Mail'}),
        }