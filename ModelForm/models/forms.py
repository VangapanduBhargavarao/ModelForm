from .models import Contact
from django.forms import ModelForm

class Contact_form(ModelForm):
    class Meta:
        model=Contact
        fields=["name", "email", "phone", "address"]

