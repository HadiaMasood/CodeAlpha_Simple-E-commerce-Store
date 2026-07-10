from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Order

QUANTITY_CHOICES = [(i, str(i)) for i in range(1, 21)]


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class AddToCartForm(forms.Form):
    quantity = forms.TypedChoiceField(
        choices=QUANTITY_CHOICES, coerce=int, initial=1
    )
    override_quantity = forms.BooleanField(required=False, initial=False, widget=forms.HiddenInput)


class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["full_name", "address", "city", "postal_code"]
        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Full name"}),
            "address": forms.TextInput(attrs={"class": "form-control", "placeholder": "Address"}),
            "city": forms.TextInput(attrs={"class": "form-control", "placeholder": "City"}),
            "postal_code": forms.TextInput(attrs={"class": "form-control", "placeholder": "Postal code"}),
        }
