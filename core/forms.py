from django import forms
from django.contrib.auth.models import User
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["name", "price", "image", "description"]

    def clean_price(self):
        price = self.cleaned_data.get("price")
        if price in (None, ""):
            raise forms.ValidationError("Introduceți un preț.")

        try:
            float(price)
        except (TypeError, ValueError):
            raise forms.ValidationError("Pretul trebuie sa fie un numbar!")

        return price


class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ["username", "email", "password"]
