# students/forms.py
from django import forms
from .models import StudentProfile, Assignment
from django.contrib.auth.models import User


class StudentRegisterForm(forms.ModelForm):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)
    role = forms.ChoiceField(choices=StudentProfile.ROLE_CHOICES)  # NEW

    class Meta:
        model = StudentProfile
        fields = ['full_name', 'department', 'matric_number', 'profile_picture', 'role']


class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)


class AssignmentUploadForm(forms.ModelForm):
    class Meta:
        model = Assignment
        fields = ['title', 'file']
