from .models import Profile
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class SignupForm (UserCreationForm):
    email = forms.EmailField(required=True)
    phone_number = forms.CharField(max_length=15, required=True)
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2',"phone_number"]

        
    def save(self, commit=True):
        user = super().save(commit=commit)

        Profile.objects.filter(user=user).update(
            phone_number=self.cleaned_data['phone_number']
        )

        return user


class UserForm (forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']



class ProfileForm (forms.ModelForm):
    class Meta:
        model = Profile
        fields = {'phone_number', 'image'}