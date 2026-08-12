from django import forms


class RegisterForm(forms.Form):
    username = forms.CharField(label="Username", max_length=50, required=True)
    email = forms.CharField(label="Email", max_length=50, required=True)
    password = forms.CharField(label="Password", max_length=50, required=True)
