from django import forms
from django.contrib.auth.forms import UserCreationForm, PasswordChangeForm, SetPasswordForm
from django.contrib.auth.models import User


class RegistrationForm(UserCreationForm):
    full_name = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'full_name', 'password1', 'password2')


class ProfileForm(forms.Form):
    full_name = forms.CharField(max_length=150, required=False, label='Full Name')
    email = forms.EmailField(required=True, label='Email Address')
    phone_number = forms.CharField(max_length=20, required=False, label='Phone Number')
    address = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False, label='Address')


class ChangePasswordForm(PasswordChangeForm):
    class Meta:
        model = User
        fields = ('old_password', 'new_password1', 'new_password2')


class PasswordResetForm(forms.Form):
    email = forms.EmailField(required=True, label='Email address')


class PasswordResetConfirmForm(SetPasswordForm):
    class Meta:
        model = User
        fields = ('new_password1', 'new_password2')
