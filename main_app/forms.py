from django import forms
from .models import Vet,Cats

class VetForm(forms.ModelForm):
    class Meta:
        model = Vet
        fields = ["vet_name", "vet_clinic"]


class CatForm(forms.ModelForm):
    class Meta:
        model = Cats
        fields = ["name", "age", "is_alive", "vet"]