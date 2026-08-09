from django import forms

class OrderForm(forms.Form):
    full_name = forms.CharField(max_length=199, label="Full Name", widget=forms.TextInput(attrs={'placeholder': 'Petar Petrovic'}))
    country = forms.CharField(max_length=32, label="Country", widget=forms.TextInput(attrs={'placeholder': 'Country'}))
    city = forms.CharField(max_length=32, label="City", widget=forms.TextInput(attrs={'placeholder': 'City'}))
    postal_code = forms.CharField(max_length=32, label="Postal Code", widget=forms.TextInput(attrs={'placeholder': 'Postal'}))
    phone = forms.CharField(max_length=32, label="Phone", widget=forms.TextInput(attrs={'placeholder': 'Phone'}))


