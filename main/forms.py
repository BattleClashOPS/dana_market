from django import forms

from django.contrib.auth.forms import AuthenticationForm


class LoginUserForm(AuthenticationForm):

    username = forms.CharField( widget=forms.TextInput(
        attrs={'class':'form-control',
               'placeholder':'Enter your username',
               'style':'height: 52px; background: #fff !important; border: 2px solid #f0f0f0; border-radius: 6px; padding-left: 15px; font-size: 15px; color: #333; transition: all 0.3s;'}
    ))



    password = forms.CharField( widget=forms.PasswordInput(
        attrs={'class':'form-control',
               'placeholder':'••••••••',
               'style':'height: 52px; background: #fff !important; border: 2px solid #f0f0f0; border-radius: 6px; padding-left: 15px; font-size: 15px; color: #333; transition: all 0.3s;'}
    ))



